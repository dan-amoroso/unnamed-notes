#!/usr/bin/env python3
"""
Simple CLI note manager using SQLite database.
Usage:
    un "note content"     - Add a new note
    un -- note content    - Add a new note (alternative syntax)
    un -l                 - List all notes
    un --list             - List all notes
"""

import sqlite3
import argparse
import sys
from datetime import datetime
import os

# Database file path
DB_FILE = os.path.expanduser("~/.unnamed_notes.db")

def init_database():
    """Initialize the SQLite database and create notes table if it doesn't exist."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def add_note(content):
    """Add a new note to the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('INSERT INTO notes (content) VALUES (?)', (content,))
    conn.commit()
    conn.close()
    
    print(f"✓ Note added: {content}")

def list_notes():
    """List all notes from the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, content, created_at FROM notes ORDER BY created_at DESC')
    notes = cursor.fetchall()
    
    if not notes:
        print("No notes found.")
        return
    
    print(f"\n📝 Notes ({len(notes)} total):")
    print("-" * 50)
    
    for note_id, content, created_at in notes:
        # Parse timestamp and format it nicely
        dt = datetime.fromisoformat(created_at)
        formatted_time = dt.strftime("%Y-%m-%d %H:%M")
        print(f"[{note_id}] {content}")
        print(f"    Added: {formatted_time}")
        print()
    
    conn.close()

def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Simple CLI note manager",
        prog="un"
    )
    
    # Add flag for listing notes
    parser.add_argument('-l', '--list', action='store_true', 
                       help='List all notes')
    
    # Parse known args to handle -- separator
    args, unknown = parser.parse_known_args()
    
    # Initialize database
    init_database()
    
    # Handle different commands
    if args.list:
        list_notes()
    elif unknown:
        # Check if the first unknown arg is '--'
        if unknown[0] == '--' and len(unknown) > 1:
            # Everything after '--' is the note content
            note_content = ' '.join(unknown[1:])
            add_note(note_content)
        else:
            # Treat all unknown args as note content (backward compatibility)
            note_content = ' '.join(unknown)
            add_note(note_content)
    else:
        # No arguments provided, show help
        parser.print_help()

if __name__ == "__main__":
    main()
