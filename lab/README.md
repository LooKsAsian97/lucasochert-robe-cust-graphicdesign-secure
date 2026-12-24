# NOVA AI Lab — Defensive Log Review

This first lab teaches basic defensive log review with **fictional sample events**. It runs locally with Python's standard library and makes no network connections.

## Requirements
- Python 3.10 or newer
- No third-party packages

## Run it
From the repository root:

```powershell
python lab/log_review.py lab/sample_logs.txt
```

If your computer uses the Python launcher:

```powershell
py lab/log_review.py lab/sample_logs.txt
```

## What it does
- Counts event types in the sample file.
- Flags source addresses with five or more fictional failed-login events.
- Prints a small summary without collecting or transmitting data.

The sample uses documentation-only IP addresses. Do not replace it with real customer, personal, or production logs. This is a learning example, not a production security monitoring system.

## Try the exercise
1. Run the sample.
2. Change the threshold in the code only for a learning experiment.
3. Add another fictional `login_failed` line to the sample.
4. Run it again and explain what changed.

## Safety
Use only fictional data or logs you are authorized to review. This lab does not scan networks, attempt logins, access accounts, or contact external systems.
