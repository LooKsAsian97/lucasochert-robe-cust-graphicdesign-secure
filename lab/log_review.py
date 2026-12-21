"""Review fictional security events locally; uses only the Python standard library."""
from collections import Counter
from pathlib import Path
import argparse


def summarize(lines, threshold=5):
    """Return event totals and sources meeting the failed-login threshold."""
    event_counts = Counter()
    failed_sources = Counter()

    for line in lines:
        fields = {}
        for token in line.strip().split():
            if "=" in token:
                key, value = token.split("=", 1)
                fields[key] = value

        event = fields.get("event")
        if not event:
            continue

        event_counts[event] += 1
        if event == "login_failed":
            source = fields.get("source", "unknown")
            failed_sources[source] += 1

    repeated = {
        source: count
        for source, count in sorted(failed_sources.items())
        if count >= threshold
    }
    return dict(sorted(event_counts.items())), repeated


def main():
    parser = argparse.ArgumentParser(
        description="Summarize fictional security events from a local text file."
    )
    parser.add_argument("file", type=Path, help="Path to a fictional sample log")
    parser.add_argument(
        "--threshold", type=int, default=5,
        help="Failed-login count that triggers a review note (default: 5)"
    )
    args = parser.parse_args()

    if args.threshold < 1:
        parser.error("--threshold must be at least 1")
    if not args.file.is_file():
        parser.error("input file does not exist")

    event_counts, repeated = summarize(
        args.file.read_text(encoding="utf-8").splitlines(),
        threshold=args.threshold,
    )

    print("NOVA AI LAB — LOCAL LOG SUMMARY")
    print("Event totals:")
    if event_counts:
        for event, count in event_counts.items():
            print(f"  {event}: {count}")
    else:
        print("  No recognized events.")

    print("Sources needing review (fictional data only):")
    if repeated:
        for source, count in repeated.items():
            print(f"  {source}: {count} failed logins")
    else:
        print("  None met the threshold.")


if __name__ == "__main__":
    main()
