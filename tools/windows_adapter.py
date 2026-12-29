"""Check the opt-in Win32 package without enabling FFI in the main library."""
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="rich-win32-") as directory:
    workspace = Path(directory)
    library = workspace / "rich"
    library.mkdir()
    for source in root.glob("*.blood"):
        shutil.copyfile(source,library/source.name)
    shutil.copytree(root/"adapters/win32",workspace/"rich_win32")
    shutil.copyfile(root/"package.lock",workspace/"package.lock")
    (workspace/"workspace.blood").write_text('Workspace { members: ["rich", "rich_win32"] }\n')
    subprocess.run(["blood","check"],cwd=workspace,check=True)
    subprocess.run(["blood","test","rich_win32"],cwd=workspace,check=True)
