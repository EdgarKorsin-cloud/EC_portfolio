from pathlib import Path
import shutil

root = Path(__file__).resolve().parent
shutil.copytree(root / "static", root / "templates" / "static", dirs_exist_ok=True)
