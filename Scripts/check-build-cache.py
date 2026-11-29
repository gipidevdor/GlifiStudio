#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-3-Clause

"""Exercise build-resource ownership and contention without compiling Swift."""

from __future__ import annotations

import os
from pathlib import Path
import select
import shlex
import signal
import subprocess
import sys
import tempfile
import time
import unittest


PROJECT = Path(__file__).resolve().parent.parent
HELPER = PROJECT / "Scripts/build-cache.sh"


class BuildCacheChecks(unittest.TestCase):
    """Keep user files and another invocation's build resources intact."""

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="glifi-cache-check-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.cache = self.root / "cache"
        self.environment = dict(os.environ)
        self.environment.update(
            GLIFI_VERIFY_CACHE=str(self.cache),
            GLIFI_VERIFY_KEEP_CACHE="0",
            GLIFI_VERIFY_MIN_FREE_GB="0",
            GLIFI_VERIFY_MAX_CACHE_GB="12",
            TMPDIR=str(self.root),
        )

    def command(self, body: str) -> list[str]:
        return ["zsh", "-fc", 'set -euo pipefail; source "$1"; ' + body,
                "build-cache-check", str(HELPER)]

    def invoke(self, body: str, **environment: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            self.command(body), env=self.environment | environment,
            capture_output=True, text=True, timeout=10,
        )

    def test_unrecognized_directory_is_preserved(self) -> None:
        self.cache.mkdir()
        sentinel = self.cache / "user-file"
        sentinel.write_text("preserve me")
        result = self.invoke(
            'trap \'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"\' EXIT; '
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"'
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(sentinel.read_text(), "preserve me")

    def test_symlink_cache_is_rejected(self) -> None:
        target = self.root / "user-directory"
        target.mkdir()
        sentinel = target / "user-file"
        sentinel.write_text("preserve me")
        self.cache.symlink_to(target, target_is_directory=True)
        result = self.invoke('glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"')
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(self.cache.is_symlink())
        self.assertEqual(sentinel.read_text(), "preserve me")

    def test_contending_cleanup_cannot_remove_active_cache(self) -> None:
        owner = subprocess.Popen(
            self.command(
                'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
                'print -r -- READY; read -r completion; '
                'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"'
            ), env=self.environment | {"GLIFI_VERIFY_KEEP_CACHE": "1"},
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True,
        )
        try:
            self.assertTrue(select.select([owner.stdout], [], [], 10)[0], "Cache owner did not become ready")
            self.assertEqual(owner.stdout.readline().strip(), "READY")
            sentinel = self.cache / "active-build"
            sentinel.write_text("still compiling")
            contender = self.invoke(
                'trap \'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"\' EXIT; '
                'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"'
            )
            self.assertNotEqual(contender.returncode, 0)
            self.assertEqual(sentinel.read_text(), "still compiling")
        finally:
            try:
                owner.communicate("finished\n", timeout=10)
            except subprocess.TimeoutExpired:
                owner.kill()
                owner.communicate(timeout=3)
                raise
        self.assertEqual(owner.returncode, 0)
        next_owner = self.invoke(
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
            'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"'
        )
        self.assertEqual(next_owner.returncode, 0, next_owner.stderr)
        self.assertFalse(self.cache.exists())

    def test_killed_owner_cannot_expose_a_live_child_cache_to_cleanup(self) -> None:
        ready = self.root / "worker-ready"
        worker = self.root / "worker.py"
        worker.write_text(
            "# SPDX-License-Identifier: BSD-3-Clause\n"
            "import os, pathlib, time\n"
            "root = pathlib.Path(os.environ['TMPDIR'])\n"
            "(root / 'cache' / 'active-build').write_text('still compiling')\n"
            "(root / 'worker-starting').write_text(str(os.getpid()))\n"
            "(root / 'worker-starting').replace(root / 'worker-ready')\n"
            "while not (root / 'worker-stop').exists():\n"
            "    time.sleep(.01)\n"
        )
        owner = subprocess.Popen(
            self.command(
                'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
                '"$GLIFI_CACHE_CHECK_PYTHON" -B "$GLIFI_CACHE_CHECK_WORKER"'
            ), env=self.environment | {
                "GLIFI_CACHE_CHECK_PYTHON": sys.executable,
                "GLIFI_CACHE_CHECK_WORKER": str(worker),
            }, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        child = None
        try:
            deadline = time.monotonic() + 10
            while not ready.exists() and time.monotonic() < deadline:
                self.assertIsNone(owner.poll(), "Cache owner exited before starting its worker")
                time.sleep(.01)
            self.assertTrue(ready.exists(), "Cache worker did not become ready")
            child = int(ready.read_text())
            owner.kill()
            owner.wait(timeout=3)
            os.kill(child, 0)
            contender = self.invoke(
                'trap \'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"\' EXIT; '
                'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"'
            )
            self.assertNotEqual(contender.returncode, 0, contender.stderr)
            self.assertEqual((self.cache / "active-build").read_text(), "still compiling")
            os.kill(child, 0)
        finally:
            (self.root / "worker-stop").write_text("stop")
            if owner.poll() is None:
                owner.kill()
                owner.wait(timeout=3)
            if child is None and ready.exists():
                child = int(ready.read_text())
            if child is not None:
                try:
                    os.kill(child, signal.SIGTERM)
                except ProcessLookupError:
                    pass

    def test_relative_recovery_cache_keeps_one_identity_after_changing_directory(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        invocation = self.root / "swift-invocation"
        swift = tools / "swift"
        swift.write_text(
            '#!/bin/sh\npwd > "$GLIFI_CACHE_CHECK_LOG"\n'
            'printf "%s\\n" "$@" >> "$GLIFI_CACHE_CHECK_LOG"\nexit 77\n'
        )
        swift.chmod(0o755)
        result = subprocess.run(
            [str(PROJECT / "Scripts/check-recovery-kill.sh")], cwd=self.root,
            env=self.environment | {
                "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                "GLIFI_VERIFY_CACHE": "cache", "GLIFI_CACHE_CHECK_LOG": str(invocation),
            }, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 77, result.stderr)
        arguments = invocation.read_text().splitlines()
        self.assertEqual(Path(arguments[0]).resolve(), PROJECT.resolve())
        scratch = Path(arguments[arguments.index("--scratch-path") + 1])
        self.assertTrue(scratch.is_absolute())
        self.assertEqual(scratch.resolve(), (self.cache / "SwiftPM").resolve())
        self.assertFalse(self.cache.exists(), "Failed recovery build left its owned cache behind")

    def test_recovery_temporary_creation_failure_releases_the_claimed_cache(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        mktemp = tools / "mktemp"
        mktemp.write_text("#!/bin/sh\nexit 79\n")
        mktemp.chmod(0o755)
        result = subprocess.run(
            [str(PROJECT / "Scripts/check-recovery-kill.sh")],
            env=self.environment | {"PATH": str(tools) + os.pathsep + os.environ["PATH"]},
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 79, result.stderr)
        self.assertFalse(self.cache.exists(), "Temporary creation failure left its owned cache behind")

    def test_recovery_cache_measurement_failure_releases_partial_ownership(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        du = tools / "du"
        du.write_text("#!/bin/sh\nexit 79\n")
        du.chmod(0o755)
        result = subprocess.run(
            [str(PROJECT / "Scripts/check-recovery-kill.sh")],
            env=self.environment | {"PATH": str(tools) + os.pathsep + os.environ["PATH"]},
            capture_output=True, text=True, timeout=10,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.cache.exists(), "Failed preparation left its partially claimed cache behind")

    def test_failed_measurement_with_numeric_output_is_not_admitted(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        du = tools / "du"
        du.write_text('#!/bin/sh\nprintf "4\\tcache\\n"\nexit 79\n')
        du.chmod(0o755)
        result = self.invoke(
            'trap \'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"\' EXIT; '
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; print ADMITTED',
            PATH=str(tools) + os.pathsep + os.environ["PATH"],
        )
        self.assertNotEqual(result.returncode, 0, "Failed du output was accepted as a valid measurement")
        self.assertNotIn("ADMITTED", result.stdout)
        self.assertFalse(self.cache.exists(), "Failed measurement left its partially claimed cache behind")
        self.assertTrue(Path(str(self.cache) + ".glifi-lock").is_file())

    def test_failed_measurement_preserves_retained_cache_and_releases_lock(self) -> None:
        prepared = self.invoke(
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
            'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"',
            GLIFI_VERIFY_KEEP_CACHE="1",
        )
        self.assertEqual(prepared.returncode, 0, prepared.stderr)
        sentinel = self.cache / "retained-build"
        sentinel.write_text("preserve the retained cache")
        lock = Path(str(self.cache) + ".glifi-lock")
        lock_inode = lock.stat().st_ino
        tools = self.root / "bin"
        tools.mkdir()
        du = tools / "du"
        du.write_text("#!/bin/sh\nexit 79\n")
        du.chmod(0o755)
        # ZERR observes rollback before ERR_EXIT terminates this shell; neither option is disabled.
        result = self.invoke(
            'trap \'if [[ -z "$glifi_cache_lock_descriptor" && -z "$glifi_cache_owned_directory" ]]; '
            'then print RELEASED; else print LEAKED; fi\' ZERR; '
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"',
            PATH=str(tools) + os.pathsep + os.environ["PATH"],
            GLIFI_VERIFY_KEEP_CACHE="1",
        )
        self.assertNotEqual(result.returncode, 0, result.stderr)
        self.assertIn("RELEASED", result.stdout)
        self.assertNotIn("LEAKED", result.stdout)
        self.assertEqual(sentinel.read_text(), "preserve the retained cache")
        self.assertFalse((self.cache / ".glifi-build-cache-active").exists())
        self.assertEqual(lock.stat().st_ino, lock_inode)
        retry = self.invoke(
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
            'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"'
        )
        self.assertEqual(retry.returncode, 0, retry.stderr)
        self.assertFalse(self.cache.exists())
        self.assertEqual(lock.stat().st_ino, lock_inode)

    def test_free_space_probe_failure_removes_verification_temporaries(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        df = tools / "df"
        df.write_text("#!/bin/sh\nexit 79\n")
        df.chmod(0o755)
        result = subprocess.run(
            [str(PROJECT / "Scripts/verify.sh"), "--macos-only"],
            env=self.environment | {"PATH": str(tools) + os.pathsep + os.environ["PATH"]},
            capture_output=True, text=True, timeout=10,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.root.glob("GlifiStudioVerify.*")), [])
        self.assertFalse(self.cache.exists())

    def test_old_unrelated_temporary_directory_is_preserved(self) -> None:
        unrelated = self.root / "GlifiOtherActiveJob"
        unrelated.mkdir()
        sentinel = unrelated / "active-work"
        sentinel.write_text("preserve me")
        old = time.time() - 7_200
        os.utime(unrelated, (old, old))
        tools = self.root / "bin"
        tools.mkdir()
        # Exercise cache ownership independently of analytical execution: the successful
        # macOS branch and failing package branch share the same acquisition and EXIT trap.
        # The package failure also creates owned BDD temporaries. Do not fabricate a passed
        # Cucumber report; the separate missing-report test keeps that validator fail-closed.
        for name, exit_status in (("xcodebuild", 0), ("swift", 77)):
            tool = tools / name
            tool.write_text(f"#!/bin/sh\nexit {exit_status}\n")
            tool.chmod(0o755)
        for arguments, exit_status in ((("--macos-app",), 0), ((), 77)):
            with self.subTest(arguments=arguments):
                result = subprocess.run(
                    [str(PROJECT / "Scripts/test.sh"), *arguments],
                    env=self.environment | {
                        "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                    },
                    capture_output=True, text=True, timeout=10,
                )
                self.assertEqual(result.returncode, exit_status, result.stderr)
                self.assertEqual(sentinel.read_text(), "preserve me")
                self.assertFalse(self.cache.exists(), "Test command left its owned cache behind")
                self.assertEqual(list(self.root.glob("GlifiStudioBDD.*")), [])

    def test_bdd_make_selector_does_not_expand_command_line_macros(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        expanded = self.root / "make-expanded-selector"
        invoked = self.root / "swift-was-invoked"
        swift = tools / "swift"
        swift.write_text("#!/bin/sh\n: > \"$GLIFI_CACHE_CHECK_SWIFT_MARKER\"\nexit 99\n")
        swift.chmod(0o755)
        selection = f"$(shell touch {shlex.quote(str(expanded))})"
        result = subprocess.run(
            ["make", "--no-print-directory", "test-bdd-dev", f"BDD_SELECT={selection}"],
            cwd=PROJECT,
            env=self.environment | {
                "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                "GLIFI_CACHE_CHECK_SWIFT_MARKER": str(invoked),
            },
            capture_output=True, text=True, timeout=10,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(expanded.exists(), "Make evaluated the selector as a command-line macro")
        self.assertFalse(invoked.exists(), "An invalid selector reached Swift")
        self.assertIn("feature BDD assente", result.stderr)
        self.assertIn("$(shell touch", result.stderr)
        self.assertFalse(self.cache.exists())
        self.assertFalse(Path(str(self.cache) + ".glifi-lock").exists())

    def test_python_version_is_rejected_before_entrypoint_side_effects(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        invoked = self.root / "tool-invocations"
        for name in ("swift", "xcodebuild", "xcode-select", "xcrun", "df", "du", "mktemp"):
            tool = tools / name
            tool.write_text(
                '#!/bin/sh\nprintf "%s\\n" ' + shlex.quote(name)
                + ' >> "$GLIFI_CACHE_CHECK_TOOL_LOG"\nexit 77\n'
            )
            tool.chmod(0o755)
        self.install_python_dispatcher(tools, (3, 9, 6))
        commands = (
            ("test.sh", "--bdd"), ("test.sh",),
            ("test.sh", "--bdd-dev", "--list"),
            ("test.sh", "--bdd-dev", "--select", "TextQuery.feature:20"),
            ("verify.sh", "--macos-only"), ("bootstrap.sh",), ("quality-static.sh",),
        )
        for arguments in commands:
            with self.subTest(arguments=arguments):
                result = subprocess.run(
                    [str(PROJECT / "Scripts" / arguments[0]), *arguments[1:]],
                    env=self.environment | {
                        "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                        "GLIFI_CACHE_CHECK_TOOL_LOG": str(invoked),
                    }, capture_output=True, text=True, timeout=20,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Python 3.10", result.stdout + result.stderr)
                self.assertFalse(invoked.exists(), "An unsupported Python reached tooling or cache probes")
                self.assertFalse(self.cache.exists())
                self.assertFalse(Path(str(self.cache) + ".glifi-lock").exists())
                self.assertEqual(list(self.root.glob("GlifiStudioBDD.*")), [])
                self.assertEqual(list(self.root.glob("GlifiStudioVerify.*")), [])

    def test_full_bdd_structural_failure_precedes_cache_and_swift(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        invoked = self.root / "swift-was-invoked"
        swift = tools / "swift"
        swift.write_text('#!/bin/sh\n: > "$GLIFI_CACHE_CHECK_SWIFT_MARKER"\nexit 77\n')
        swift.chmod(0o755)
        self.install_python_dispatcher(tools, (3, 10, 0), reject_bdd_structure=True)
        commands = (("test.sh", "--bdd"), ("test.sh",), ("verify.sh", "--macos-only"))
        for arguments in commands:
            with self.subTest(arguments=arguments):
                result = subprocess.run(
                    [str(PROJECT / "Scripts" / arguments[0]), *arguments[1:]],
                    env=self.environment | {
                        "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                        "GLIFI_CACHE_CHECK_SWIFT_MARKER": str(invoked),
                    }, capture_output=True, text=True, timeout=10,
                )
                self.assertEqual(result.returncode, 81, result.stderr)
                self.assertIn("BDD_STRUCTURAL_REJECTION", result.stderr)
                self.assertFalse(invoked.exists(), "Invalid BDD structure reached Swift")
                self.assertFalse(self.cache.exists())
                self.assertFalse(Path(str(self.cache) + ".glifi-lock").exists())
                self.assertEqual(list(self.root.glob("GlifiStudioBDD.*")), [])
                self.assertEqual(list(self.root.glob("GlifiStudioVerify.*")), [])

    def test_bdd_child_filters_match_full_and_selected_runs(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        observed = self.root / "swift-environment"
        observed_arguments = self.root / "swift-arguments"
        swift = tools / "swift"
        swift.write_text(
            '#!/bin/sh\n{\n'
            '  if [ "${CUCUMBER_TAGS+x}" ]; then printf "CUCUMBER_TAGS=%s\\n" "$CUCUMBER_TAGS"; fi\n'
            '  if [ "${CUCUMBER_SCENARIOS+x}" ]; then printf "CUCUMBER_SCENARIOS=%s\\n" "$CUCUMBER_SCENARIOS"; fi\n'
            '} > "$GLIFI_CACHE_CHECK_ENVIRONMENT"\n'
            'printf "%s\\n" "$@" > "$GLIFI_CACHE_CHECK_ARGUMENTS"\nexit 77\n'
        )
        swift.chmod(0o755)
        self.install_python_dispatcher(tools, (3, 10, 0))
        inherited = {"CUCUMBER_TAGS": "never-match", "CUCUMBER_SCENARIOS": "Features/Other.feature:1"}
        environment = self.environment | inherited | {
            "PATH": str(tools) + os.pathsep + os.environ["PATH"],
            "GLIFI_CACHE_CHECK_ENVIRONMENT": str(observed),
            "GLIFI_CACHE_CHECK_ARGUMENTS": str(observed_arguments),
        }
        selection = "TextQuery.feature:20"
        expanded = subprocess.run(
            [sys.executable, "-B", str(PROJECT / "Scripts/check-bdd.py"),
             "--select", selection, "--runner-selection"],
            capture_output=True, text=True, check=True, timeout=10,
        ).stdout.strip()
        for arguments, expected_selection in (
            (("--bdd",), None), ((), None), (("--bdd-dev", "--select", selection), expanded),
        ):
            with self.subTest(arguments=arguments):
                result = subprocess.run(
                    [str(PROJECT / "Scripts/test.sh"), *arguments], env=environment,
                    capture_output=True, text=True, timeout=10,
                )
                self.assertEqual(result.returncode, 77, result.stderr)
                child = dict(line.split("=", 1) for line in observed.read_text().splitlines() if "=" in line)
                self.assertNotIn("CUCUMBER_TAGS", child)
                self.assertEqual(child.get("CUCUMBER_SCENARIOS"), expected_selection)
                swift_arguments = observed_arguments.read_text().splitlines()
                self.assertEqual(swift_arguments[0], "test")
                self.assertEqual(swift_arguments.count("--filter"), 1 if arguments else 0)
                if arguments:
                    self.assertEqual(swift_arguments[swift_arguments.index("--filter") + 1], "GlifiBDDTests")
                self.assertFalse(self.cache.exists())
                self.assertEqual(list(self.root.glob("GlifiStudioBDD.*")), [])

    def install_python_dispatcher(
        self, tools: Path, probe_version: tuple[int, int, int], *, reject_bdd_structure: bool = False
    ) -> None:
        """Execute the real version probe with a controlled version, delegating scripts unchanged."""
        dispatcher = self.root / "python-dispatcher.py"
        dispatcher.write_text(
            "# SPDX-License-Identifier: BSD-3-Clause\n"
            "import os, sys\n"
            "arguments = sys.argv[1:]\n"
            "if '-c' in arguments:\n"
            "    index = arguments.index('-c')\n"
            f"    sys.version_info = {probe_version!r}\n"
            "    sys.argv = ['-c', *arguments[index + 2:]]\n"
            "    exec(compile(arguments[index + 1], '<python-version-probe>', 'exec'), {'__name__': '__main__'})\n"
            "    raise SystemExit(0)\n"
            + ("if any(argument.endswith('Scripts/check-bdd.py') for argument in arguments) and '--report' not in arguments:\n"
               "    print('BDD_STRUCTURAL_REJECTION', file=sys.stderr)\n"
               "    raise SystemExit(81)\n" if reject_bdd_structure else "")
            + f"os.execv({sys.executable!r}, [{sys.executable!r}, *arguments])\n"
        )
        python = tools / "python3"
        python.write_text(
            "#!/bin/sh\nexec " + shlex.quote(sys.executable) + " -B "
            + shlex.quote(str(dispatcher)) + ' "$@"\n'
        )
        python.chmod(0o755)

    def test_missing_bdd_report_rejects_successful_swift_stub_and_cleans_owned_files(self) -> None:
        tools = self.root / "bin"
        tools.mkdir()
        invoked = self.root / "swift-report-path"
        swift = tools / "swift"
        swift.write_text(
            '#!/bin/sh\nprintf "%s\\n" "$CUCUMBER_REPORT_PATH" > "$GLIFI_CACHE_CHECK_REPORT_PATH"\nexit 0\n'
        )
        swift.chmod(0o755)
        for arguments in ((), ("--bdd",), ("--bdd-dev", "--select", "TextQuery.feature:20")):
            with self.subTest(arguments=arguments):
                invoked.unlink(missing_ok=True)
                result = subprocess.run(
                    [str(PROJECT / "Scripts/test.sh"), *arguments],
                    env=self.environment | {
                        "PATH": str(tools) + os.pathsep + os.environ["PATH"],
                        "GLIFI_CACHE_CHECK_REPORT_PATH": str(invoked),
                    }, capture_output=True, text=True, timeout=10,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Verifica BDD fallita", result.stderr)
                self.assertTrue(invoked.is_file(), "The missing-report check was not reached after Swift")
                self.assertTrue(invoked.read_text().strip(), "Swift did not receive a report path")
                self.assertFalse(self.cache.exists())
                self.assertEqual(list(self.root.glob("GlifiStudioBDD.*")), [])

    def test_owned_cache_respects_exact_size_cap(self) -> None:
        prepare = 'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
        release = 'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"'
        first = self.invoke(prepare + release, GLIFI_VERIFY_KEEP_CACHE="1")
        self.assertEqual(first.returncode, 0, first.stderr)
        payload = self.cache / "regenerable-build"
        payload.write_bytes(b"x" * 4_096)
        second = self.invoke(
            prepare + release, GLIFI_VERIFY_KEEP_CACHE="1", GLIFI_VERIFY_MAX_CACHE_GB="0"
        )
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertFalse(payload.exists())
        self.assertTrue(self.cache.is_dir())

    def test_invalid_size_configuration_fails_without_removal(self) -> None:
        first = self.invoke(
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
            'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"', GLIFI_VERIFY_KEEP_CACHE="1"
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        sentinel = self.cache / "build"
        sentinel.write_text("preserve me")
        result = self.invoke(
            'trap \'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"\' EXIT; '
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"', GLIFI_VERIFY_MAX_CACHE_GB="-1"
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(sentinel.read_text(), "preserve me")

    def test_retained_cache_release_preserves_an_unrecognized_replacement_directory(self) -> None:
        result = self.invoke(
            'glifi_prepare_build_cache "$GLIFI_VERIFY_CACHE"; '
            'mv "$GLIFI_VERIFY_CACHE" "$GLIFI_VERIFY_CACHE-saved"; '
            'mkdir "$GLIFI_VERIFY_CACHE"; '
            'print -r -- user-data > "$GLIFI_VERIFY_CACHE/.glifi-build-cache-active"; '
            'glifi_release_build_cache "$GLIFI_VERIFY_CACHE"',
            GLIFI_VERIFY_KEEP_CACHE="1",
        )
        self.assertNotEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.cache / ".glifi-build-cache-active").read_text(), "user-data\n")


if __name__ == "__main__":
    unittest.main()
