"""Core demo logic for the cueaudit Streamlit demo.

Runs the shipped cueaudit package on the bundled sample bank
of 12 constructed items. The bank holds one firing case for
each of the nine rules and three items that draw no flag.
Returns the per item flags table, the rule counts, and the
bank level cue statistics.
"""

import json
import os

from cueaudit import audit_items, bank_statistics

SAMPLE_FILE = os.path.join(os.path.dirname(__file__), "worked_example.json")


def load_sample_items():
    """Load the 12 sample items from the bundled sample file."""
    from cueaudit import Item

    with open(SAMPLE_FILE, encoding="utf-8") as fh:
        raw = json.load(fh)
    return [
        Item(d["item_id"], d["stem"], tuple(d["options"]), d["key"])
        for d in raw
    ]


def run_sample_audit():
    """Audit the sample bank.

    Returns (rows, counts_text, stats_text) where rows is one
    dict per flag, plus one row per item that drew no flag.
    """
    items = load_sample_items()
    report = audit_items(items)
    rows = []
    for result in report.results:
        if not result.flags:
            rows.append(
                {
                    "item": result.item_id,
                    "rule": "",
                    "severity": "",
                    "flag": "no flags",
                }
            )
            continue
        for flag in result.flags:
            rows.append(
                {
                    "item": result.item_id,
                    "rule": flag.rule_id,
                    "severity": flag.severity,
                    "flag": flag.detail,
                }
            )
    counts = ", ".join(
        f"{rule} {n}" for rule, n in sorted(report.counts.items())
    )
    counts_text = f"Counts: {counts}"
    stats = bank_statistics(items)
    stats_text = (
        f"Bank items: {stats.n_items}. "
        f"Mean options per item: {stats.n_options_mean}. "
        f"Key position shares: "
        f"{', '.join(str(round(s, 3)) for s in stats.key_position_shares)}. "
        f"Key position spread: {round(stats.key_position_spread, 3)}. "
        f"Unique longest items: {stats.unique_longest_items}. "
        f"Longest option key rate: {round(stats.longest_option_key_rate, 3)}. "
        f"Longest option edge: {round(stats.longest_option_edge, 3)}. "
        f"Duplicate option items: {stats.duplicate_option_items}. "
        f"Duplicate option share: {round(stats.duplicate_option_share, 3)}."
    )
    return rows, counts_text, stats_text
