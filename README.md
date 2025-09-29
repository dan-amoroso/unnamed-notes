# Unnamed Notes CLI

A simple command-line note manager that stores notes in a SQLite database.

## Installation

1. Make the script executable:
```bash
chmod +x un.py
```

2. (Optional) Create a symlink for easy access:
```bash
ln -s /path/to/unnamed-notes/un.py /usr/local/bin/un
```

## Usage

### Add a note
```bash
un "your note content here"
# or
un -- your note content here
```

### List all notes
```bash
un -l
# or
un --list
```

### Show help
```bash
un -h
# or
un --help
```

## Features

- ✅ Add notes from command line
- ✅ List all notes with timestamps
- ✅ SQLite database storage (stored in `~/.unnamed_notes.db`)
- ✅ No external dependencies (uses Python standard library only)
- ✅ Notes are ordered by creation time (newest first)

## Database

Notes are stored in a SQLite database located at `~/.unnamed_notes.db` with the following schema:

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Examples

```bash
# Add a note (quoted syntax)
un "nora likes orchids"

# Add a note (-- syntax)
un -- dan likes to code

# Add another note
un "remember to buy groceries"

# List all notes
un -l
```

Output:
```
📝 Notes (3 total):
--------------------------------------------------
[3] dan likes to code
    Added: 2024-01-15 14:31

[2] remember to buy groceries
    Added: 2024-01-15 14:30

[1] nora likes orchids
    Added: 2024-01-15 14:29
```
