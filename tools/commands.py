"""Exercise the native CLI against the pinned modules in fresh processes."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from project import ROOT, pinned_reference

reference = pinned_reference()


def check(program, work, standalone=False):
    env = os.environ.copy()
    for key in (
        "FORCE_COLOR",
        "NO_COLOR",
        "TTY_INTERACTIVE",
        "TTY_COMPATIBLE",
        "COLORTERM",
        "JUPYTER_COLUMNS",
        "TERM",
        "MANPAGER",
        "PAGER",
    ):
        env.pop(key, None)
    env.update(PYTHONPATH=str(reference), COLUMNS="80", LINES="25", PYTHONUTF8="1")

    binaries = {}

    def invoke(module, args, data):
        if standalone:
            if module not in binaries:
                target = work / module
                subprocess.run(
                    ["blood", "build", f"rich.{module}.main", "-o", str(target)],
                    cwd=ROOT,
                    check=True,
                )
                binaries[module] = target
            return run([binaries[module], *args], data)
        return run([program, module, *args], data)

    def run(args, data):
        return subprocess.run(
            args,
            cwd=work,
            check=False,
            env=env,
            input=data.encode(),
            capture_output=True,
            timeout=45,
        )

    cases = [
        ("json", ["-"], '{"name":"café","items":[1,2]}'),
        ("json", ["-", "-i", "0"], '{"a":1}'),
        ("json", ["--indent=4", "sample.json"], ""),
        ("markdown", ["-", "-w", "16"], "[site](https://x)"),
        ("markdown", ["-", "-w", "16", "-y"], "[site](https://x)"),
        ("markdown", ["-", "-w", "8", "-c"], "**hi**"),
        ("markdown", ["sample.md", "--justify", "--width", "30"], ""),
        ("markdown", ["-", "--page", "-t", "default", "-i", "python"], "hello"),
        ("syntax", ["-", "-r", "-w", "6"], "123456789"),
        ("syntax", ["-", "-l", "--highlight-line=-1"], "x"),
        ("syntax", ["-", "-l", "-s", "-w", "8"], "123456789"),
        ("syntax", ["-", "-l", "-s", "-w", "8", "-p", "1"], "123456789"),
        ("syntax", ["-", "-l", "-w", "10", "--highlight-line", "2"], "x\ny"),
        ("syntax", ["sample.py", "-i", "-p", "1", "-w", "30", "-t", "default"], ""),
        ("syntax", ["-", "-c", "-x", "python", "-b", "black", "-w", "18"], "print(42)"),
        ("default_styles", [], ""),
        ("default_styles", ["--html"], ""),
    ]
    (work / "sample.py").write_text("def f():\n    return 2\n")
    (work / "sample.md").write_text("Rich **text** wraps at the given width.")
    (work / "sample.json").write_text('[true,null,{"a":42}]')
    failed = []
    environments = [
        ("TERM", "xterm-256color"),
        ("TERM", "dumb"),
        ("COLORTERM", "truecolor"),
    ]
    scenarios = [(module, args, data, {}) for module, args, data in cases]
    for key, value in environments:
        scenarios.append(
            ("syntax", ["-", "-c", "-x", "python", "-w", "8"], "x=1", {key: value})
        )
    for module, args, data, overrides in scenarios:
        env.update(overrides)
        expected = run([sys.executable, "-m", "rich." + module, *args], data)
        actual = invoke(module, args, data)
        for key in overrides:
            env.pop(key)
        if expected.returncode:
            raise RuntimeError(expected.stderr)
        if actual.returncode or actual.stderr or actual.stdout != expected.stdout:
            at = next(
                (
                    i
                    for i, (a, b) in enumerate(zip(actual.stdout, expected.stdout))
                    if a != b
                ),
                min(len(actual.stdout), len(expected.stdout)),
            )
            failed.append(
                (
                    module,
                    args,
                    at,
                    expected.stdout[at : at + 80],
                    actual.stdout[at : at + 80],
                    actual.stderr[:180],
                )
            )
    for module, args, data, code, detail in [
        ("json", ["-", "-i", "nope"], "{}", 2, b"indent"),
        ("json", ["absent.json"], "", 255, b"Unable to read"),
        ("json", ["-"], "bad", 1, b"JSONDecodeError"),
        ("markdown", [], "", 2, b"path"),
        ("syntax", ["--word-wrap", "-"], "x", 2, b"word-wrap"),
    ]:
        actual = invoke(module, args, data)
        if (
            actual.returncode != code
            or actual.stdout
            or detail.lower() not in actual.stderr.lower()
        ):
            failed.append((module, args, actual.returncode, actual.stderr[:180]))
    for module in ("json", "syntax", "markdown", "default_styles"):
        result = invoke(module, ["--help"], "")
        if result.returncode or b"usage" not in result.stdout.lower():
            failed.append((module, "help", result.stdout[:150], result.stderr[:100]))
    report = invoke("diagnose", [], "")
    if (
        report.returncode
        or report.stderr
        or not all(
            token in report.stdout
            for token in (
                b"WindowsConsoleFeatures",
                b"Environment Variables",
                b"platform=",
            )
        )
    ):
        failed.append(
            ("diagnose", report.returncode, report.stdout[:100], report.stderr[:100])
        )
    reference_catalog = work / "reference-emoji.html"
    expected = run([sys.executable, "-m", "rich.emoji", str(reference_catalog)], "")
    if expected.returncode:
        raise RuntimeError(expected.stderr)
    catalog = work / "emoji.html"
    result = invoke("emoji", [str(catalog)], "")
    if (
        result.returncode
        or result.stderr
        or not catalog.exists()
        or result.stdout != expected.stdout
        or catalog.read_bytes() != reference_catalog.read_bytes()
    ):
        failed.append(
            ("emoji", result.returncode, result.stdout[:100], result.stderr[:100])
        )
    terminal_cases = 0
    if os.name == "posix":
        import pty
        import termios
        import tty

        def terminal(command, data, overrides):
            child_env = {**env, **overrides}
            child_env.pop("LINES", None)
            if "COLUMNS" not in overrides:
                child_env.pop("COLUMNS", None)
            master, slave = pty.openpty()
            try:
                tty.setraw(slave)
                if hasattr(termios, "tcsetwinsize"):
                    termios.tcsetwinsize(slave, (24, 36))
                else:
                    import fcntl
                    import struct

                    fcntl.ioctl(
                        slave, termios.TIOCSWINSZ, struct.pack("HHHH", 24, 36, 0, 0)
                    )
                subprocess.run(
                    command,
                    cwd=work,
                    env=child_env,
                    input=data.encode(),
                    stdout=slave,
                    stderr=subprocess.PIPE,
                    check=True,
                    timeout=15,
                )
                os.set_blocking(master, False)
                chunks = []
                while True:
                    try:
                        block = os.read(master, 4096)
                    except BlockingIOError:
                        break
                    if not block:
                        break
                    chunks.append(block)
                return b"".join(chunks)
            finally:
                os.close(slave)
                os.close(master)

        for module, args, data in [
            ("json", ["-"], '{"x":[1,true,null]}'),
            ("markdown", ["-"], "**hi**"),
            ("syntax", ["-", "-x", "python", "-w", "16"], "print(42)"),
        ]:
            for overrides in [
                {"TERM": "xterm-256color"},
                {"TERM": "dumb"},
                {"TERM": "xterm", "NO_COLOR": "1"},
                {"TERM": "xterm", "COLORTERM": "truecolor"},
                {"TERM": "xterm", "COLUMNS": "28"},
            ]:
                expected_tty = terminal(
                    [sys.executable, "-m", "rich." + module, *args], data, overrides
                )
                command = [binaries[module]] if standalone else [program, module]
                actual_tty = terminal([*command, *args], data, overrides)
                if expected_tty != actual_tty:
                    failed.append((module, overrides, expected_tty, actual_tty))
                terminal_cases += 1
    if failed:
        raise SystemExit("\n".join(map(str, failed)))
    print(
        f"{len(scenarios)} reference outputs, {terminal_cases} terminal comparisons, five CLI failures and four help pages, diagnostics and emoji export verified"
    )


with tempfile.TemporaryDirectory(prefix="rich-cli-") as directory:
    work = Path(directory)
    standalone = "--standalone" in sys.argv
    if standalone:
        program = None
    elif len(sys.argv) == 2:
        program = Path(sys.argv[1]).resolve()
    else:
        program = work / "rich"
        subprocess.run(
            ["blood", "build", "rich.commands.main", "-o", str(program)],
            cwd=ROOT,
            check=True,
        )
    check(program, work, standalone)
