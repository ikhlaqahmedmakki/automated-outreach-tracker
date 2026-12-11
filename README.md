# Automated Outreach & Follow-Up Tracker

## Overview
This repository provides an automated candidate outreach tracking and follow-up generation system. It tracks candidate communication statuses, filters stagnant leads, and automatically generates personalized follow-up email drafts.

## Structure
- `scripts/outreach_bot.py`: Python script to generate synthetic outreach records, filter candidates with no reply over 7+ days, and compile email drafts.
- `outreach_tracker.xlsx`: Structured tracking spreadsheet containing candidate statuses and contact dates.
- `email_drafts.txt`: Generated text file containing personalized follow-up email templates for stagnant candidates.

## Usage
Run the outreach bot script:
```bash
python scripts/outreach_bot.py
```
