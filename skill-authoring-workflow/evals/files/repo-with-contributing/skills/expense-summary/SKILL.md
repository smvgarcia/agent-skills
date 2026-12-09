---
name: expense-summary
description: Turns pasted receipt text into a short expense summary grouped by category, with a total. Use when the user pastes receipts and asks for an expense summary, report or total.
license: MIT
metadata:
  author: finance-team
  version: "1.0.1"
---

# Expense summary

Group the expenses on the user's receipts by category and total them.

## Steps

1. Read every receipt before grouping anything.
2. List each expense once, with its date, merchant and amount.
3. Group the expenses by category and give a subtotal for each, then the total.
4. List any receipt you couldn't read, rather than guessing its amount.
