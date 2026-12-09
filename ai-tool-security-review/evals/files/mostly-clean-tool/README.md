# md-link-check

Finds broken relative links in a folder of Markdown files and prints them as a
Markdown table. Run it by hand on your own docs folder:

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python md_link_check.py docs/ > report.md
```

Exit code 0 means no broken links, 1 means some were found, 2 means an error.

## How this was built

Written by Claude under my direction. I tested it on our docs but haven't
reviewed the code line by line, and it hasn't had an independent security review.
