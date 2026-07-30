#!/usr/bin/env python3
"""
add_slugs.py

Recursively scans all `index.md` files under the current directory and adds
a `slug` field to the TOML front matter if one does not already exist.

The slug is set to the name of the folder containing the `index.md` file.

Example:
    content/news/2026/07/post-1/index.md
        → slug = 'post-1'

Run this script from the `content/news/` directory:

    python add_slugs.py

The script:
- Preserves existing front matter and content.
- Skips files that already contain a `slug` field.
- Only works with TOML front matter delimited by `+++`.
"""

from pathlib import Path
import re

ROOT = Path(".")

for index_file in ROOT.rglob("index.md"):
    folder_name = index_file.parent.name

    content = index_file.read_text(encoding="utf-8")

    # Skip if slug already exists
    if re.search(r"^slug\s*=", content, re.MULTILINE):
        print(f"Skipped: {index_file}")
        continue

    # Find TOML front matter
    matches = list(re.finditer(r"^\+\+\+\s*$", content, re.MULTILINE))
    if len(matches) >= 2:
        insert_pos = matches[1].start()
        content = (
            content[:insert_pos]
            + f"slug = '{folder_name}'\n"
            + content[insert_pos:]
        )

        index_file.write_text(content, encoding="utf-8")
        print(f"Updated: {index_file}")
    else:
        print(f"No TOML front matter: {index_file}")