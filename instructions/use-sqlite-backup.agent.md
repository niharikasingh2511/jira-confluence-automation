- Workflow: back up a SQLite database with `tools/sqlite_backup.py` instead of copying the file by hand.
- **When to use:**
  + The user asks to back up the database, or for the daily backup step in `docs/backlog.md`.
  + Do not use it to restore. Restoring needs its own script and a tested procedure.
  + Do not copy a live `.db` file with `cp`. That can give a broken backup.
- **Input format:**
  + Database path: an existing SQLite file. Required.
  + Destination folder: default `backups`.
  + Keep: number of newest backups to keep. Default 14, 0 keeps all.
  + If the database path is missing, ask for it. Do not guess.
- **Processing steps:**
  + Run `python3 tools/sqlite_backup.py DATABASE [--dest-dir DIR] [--keep N]`.
  + Example: `python3 tools/sqlite_backup.py data/notes.db --dest-dir backups --keep 14`.
  + If the tool exits with an error, report the message and ask for corrected input.
  + For scheduling, call the same command from cron or a container. Do not write a second backup method.
- **Output format:**
  + Bullets: Backup file path, Size, Tables, Integrity result, Old backups removed.
  + Copy the values from the tool output. Do not recalculate them.
- **Constraints:**
  + The source database is opened read-only. Never modify it.
  + `--keep` deletes old backups in the destination folder. Confirm with the user before using a value lower than the default.
  + Do not say a backup is restorable. Only a restore test shows that.
