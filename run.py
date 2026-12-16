"""Запуск без pip. Эта команда работает из чистого клона репозитория."""

import sys
import tempfile
from pathlib import Path

if sys.version_info[:2] != (3, 12):
    raise SystemExit("Нужен Python 3.12. В Windows запустите py -3.12 run.py")
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
try:
    from printwatch import app, store
except ImportError as error:
    raise SystemExit(f"Проверьте Python 3.12 и Tkinter (python3.12 -m tkinter). {error}") from error

if __name__ == "__main__":
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as folder:
            db_path = Path(folder) / "check.sqlite"
            root = app.create_window(db_path)
            root.update()
            for photo in store.FRAMES.glob("*.png"):
                app.tk.PhotoImage(file=photo)
            root.destroy()
            db = store.connect(db_path)
            try:
                rows = [r for s in store.SESSIONS for r in store.frames(db, s)]
                if len(rows) != 30 or not all(
                    (store.FRAMES / r["image_ref"]).is_file() for r in rows
                ):
                    raise SystemExit("Проверьте папку src/printwatch/frames")
                print("OK · Python 3.12 · Tk · SQLite · 30 PNG")
            finally:
                db.close()
    else:
        app.main()
