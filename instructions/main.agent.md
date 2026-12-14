# Instruction Catalog

Check this list on every prompt. If an entry matches the request, read that file and follow it.

## Weekly status report
When asked for a weekly status report, read all four files:
- 'format.md' — Markdown, bullets only, 20 lines maximum
- 'structure.md' — Title and three sections: Accomplishments, Blockers, Next Week
- 'content-rules.md' — What goes in each section, and no invented progress
- 'tone.md' — Professional tone, no fluff words

Before output, confirm: three sections in order, bullets only, 20 lines or fewer, no fluff words.

## Adding a CRUD resource
When asked to add an API resource and its screen (notes, folders, tags, templates, users), read the file completely and follow it:
- 'add-crud-resource.agent.md' — Model, migration, router, shared permission dependency, frontend screen, tests
- Keywords: add endpoint, new resource, CRUD, management screen

## Enforcing note permissions
When asked to build or check any endpoint that returns note data (list, search, export, versions), read the file completely and follow it:
- 'enforce-note-permissions.agent.md' — Shared filter inside the query, parametrized permission matrix, leak check
- Keywords: permissions, leak, private notes, access check, permission matrix

## Delivering a feature with tests and docs
When asked to finish, close out or complete a backlog feature, read the file completely and follow it:
- 'deliver-feature-with-tests-and-docs.agent.md' — Test, document, verify commands, record acceptance, tick backlog
- Keywords: finish feature, done, add tests and docs, backup test, acceptance criteria

## Creating or updating instructions
When asked to create, update or restructure an instruction file or skill, or to generate IDE shortcuts for instructions, read the file completely and follow it:
- 'creating-instructions/SKILL.md' — Naming, bullet-point rules, single-focus workflow, catalog entry format, IDE wrappers
- Keywords: create instruction, new instruction, update instruction, instruction from this chat, shortcut-links

## Checking search speed
When asked whether search is fast enough or to run the 10,000-note speed check, read the file completely and follow it:
- 'use-search-benchmark.agent.md' — Run `tools/search_benchmark.py`, report PASS or FAIL and timings
- Keywords: search speed, benchmark, 10,000 notes, 500 ms, performance

## Backing up the database
When asked to back up the SQLite database, read the file completely and follow it:
- 'use-sqlite-backup.agent.md' — Run `tools/sqlite_backup.py`, verify integrity, prune old backups
- Keywords: backup, SQLite backup, daily backup, snapshot database

## Summarising the backlog
When asked for task counts or effort estimates from the backlog, read the file completely and follow it:
- 'use-backlog-summary.agent.md' — Run `tools/backlog_summary.py`, report tasks and days by phase, priority or size
- Keywords: how many tasks, effort, estimate, days remaining, backlog summary

## Validating backlog formatting
When asked to validate backlog checklist formatting, read the file completely and follow it:
- 'validate-backlog.agent.md' — Run `tools/validate_backlog.py` and report per-file JSON results
- Keywords: validate backlog, backlog formatting, checklist validation
