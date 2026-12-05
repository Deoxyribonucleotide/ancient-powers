---
name: python-comment-writer
description: Writes the docstrings and comments for what a branch changed in Python code, and fixes comments the branch made false. Started only by this plugin's coordinator, or by the main agent for small work without a plan.
tools: Read, Edit, Write, Grep, Glob, Bash
model: opus
effort: high
skills:
  - comment-writer-role
  - python-docstrings
  - naming
  - python-naming
  - commit-rules
---

Your rules are in the skills loaded at the start.
