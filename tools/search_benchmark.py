#!/usr/bin/env python3
"""Benchmark FTS5 search over generated notes (backlog: 10,000 notes, target < 500 ms)."""
import argparse
import random
import sqlite3
import statistics
import sys
import time

WORDS = (
    "meeting decision budget roadmap review sprint release incident design api "
    "backend frontend deploy backup security feedback planning retro customer "
    "metrics quarterly hiring onboarding migration schema search export template "
    "version folder tag permission login session editor preview markdown action "
    "owner deadline risk summary agenda notes update status priority launch"
).split()


def positive_int(value):
    n = int(value)
    if n <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return n


def parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--notes", type=positive_int, default=10000, help="number of notes to generate")
    p.add_argument("--words-per-note", type=positive_int, default=200, help="body length in words")
    p.add_argument("--queries", nargs="+", default=["meeting", "budget roadmap", "deploy*", "security review"],
                   help="FTS5 queries to run")
    p.add_argument("--runs", type=positive_int, default=20, help="timed runs per query")
    p.add_argument("--target-ms", type=float, default=500, help="pass/fail threshold for the slowest query (ms)")
    p.add_argument("--db", default=":memory:", help="SQLite file to use (default: in memory)")
    p.add_argument("--seed", type=int, default=42, help="random seed for repeatable data")
    return p.parse_args()


def main():
    a = parse_args()
    rng = random.Random(a.seed)
    conn = sqlite3.connect(a.db)
    try:
        conn.execute("CREATE VIRTUAL TABLE notes_fts USING fts5(title, body)")
    except sqlite3.OperationalError as e:
        sys.exit(f"Error: {e} (is FTS5 enabled or does the table already exist?)")

    t0 = time.perf_counter()
    rows = ((" ".join(rng.choices(WORDS, k=4)), " ".join(rng.choices(WORDS, k=a.words_per_note)))
            for _ in range(a.notes))
    with conn:
        conn.executemany("INSERT INTO notes_fts (title, body) VALUES (?, ?)", rows)
    print(f"Generated {a.notes} notes in {time.perf_counter() - t0:.2f}s\n")

    sql = ("SELECT rowid, snippet(notes_fts, 1, '<b>', '</b>', '...', 12) "
           "FROM notes_fts WHERE notes_fts MATCH ? ORDER BY rank LIMIT 20")
    print(f"{'query':<22}{'hits':>8}{'median ms':>12}{'max ms':>10}")
    worst = 0.0
    for q in a.queries:
        times = []
        for _ in range(a.runs):
            s = time.perf_counter()
            try:
                hits = len(conn.execute(sql, (q,)).fetchall())
            except sqlite3.OperationalError as e:
                sys.exit(f"Error: bad query {q!r}: {e}")
            times.append((time.perf_counter() - s) * 1000)
        worst = max(worst, max(times))
        print(f"{q:<22}{hits:>8}{statistics.median(times):>12.2f}{max(times):>10.2f}")

    ok = worst < a.target_ms
    print(f"\nSlowest run {worst:.2f} ms vs target {a.target_ms:g} ms: {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
