"""Check the README application with Rich fetched as a Git dependency."""

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from project import ROOT, copy_library


def check_fetched():
    with tempfile.TemporaryDirectory(prefix="rich-fetched-") as directory:
        library = Path(directory) / "rich"
        copy_library(library)
        shutil.copytree(ROOT / "tests", library / "tests")
        shutil.copyfile(ROOT / "package.lock", library / "package.lock")

        def git(*args):
            subprocess.run(["git", *args], cwd=library, check=True)

        git("init", "-q")
        git("add", "src", "tests", "package.blood", "package.lock")
        git(
            "-c",
            "user.name=Package Test",
            "-c",
            "user.email=test@example.org",
            "commit",
            "--no-gpg-sign",
            "-qm",
            "Test the working source",
        )
        git("tag", "--no-sign", "snapshot")

        app = Path(directory) / "app"
        app.mkdir()
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        example = readme.split("```blood\n", 1)[1].split("```", 1)[0]
        (app / "main.blood").write_text(example, encoding="utf-8")
        (app / "package.blood").write_text(
            'Package { name: "app", entry: "app.main", deps: [Dep { name: "rich", '
            f'source: .Git {{ url: "{library.as_uri()}", tag: "snapshot" }}, '
            "caps: [.Stdio, .Fs, .Env, .Clock, .Tty, .Process, .Scheduler] }] }\n",
            encoding="utf-8",
        )
        env = {**os.environ, "BLOOD_PKG_ALLOW_LOCAL": "1"}
        for args in (["pkg", "lock"], ["check"]):
            subprocess.run(["blood", *args], cwd=app, env=env, check=True)


if __name__ == "__main__":
    check_fetched()
