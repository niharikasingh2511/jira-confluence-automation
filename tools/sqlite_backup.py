#!/usr/bin/env python3
"""Make a timestamped online backup of a SQLite database and verify it."""
import argparse
import sqlite3
import sys
from datetime import datetime
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("database", help="path to the SQLite database file")
    p.add_argument("--dest-dir", default="backups", help="folder for backups (default: backups)")
    p.add_argument("--keep", type=int, default=14, help="newest backups to keep, 0 = keep all (default: 14)")
    a = p.parse_args()

    src_path = Path(a.database)
    if not src_path.is_file():
        sys.exit(f"Error: database not found: {src_path}")
    if a.keep < 0:
        sys.exit("Error: --keep must be 0 or more")

    dest_dir = Path(a.dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{src_path.stem}-{datetime.now():%Y%m%d-%H%M%S}.db"

    src = sqlite3.connect(f"file:{src_path}?mode=ro", uri=True)
    dst = sqlite3.connect(dest)
    try:
        src.backup(dst)
        result = dst.execute("PRAGMA integrity_check").fetchone()[0]
        tables = dst.execute("SELECT count(*) FROM sqlite_master WHERE type='table'").fetchone()[0]
    except sqlite3.Error as e:
        dst.close()
        dest.unlink(missing_ok=True)
        sys.exit(f"Error: backup failed: {e}")
    finally:
        src.close()
        dst.close()

    if result != "ok":
        dest.unlink(missing_ok=True)
        sys.exit(f"Error: integrity check failed: {result}")

    print(f"Backup: {dest} ({dest.stat().st_size} bytes, {tables} tables, integrity ok)")

    if a.keep:
        old = sorted(dest_dir.glob(f"{src_path.stem}-*.db"))[:-a.keep]
        for f in old:
            f.unlink()
            print(f"Removed old backup: {f.name}")


if __name__ == "__main__":
    main()
