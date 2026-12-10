"""cueaudit demo, Streamlit version.

Runs the shipped cueaudit package on its own bundled sample
bank: 12 constructed items, one firing case for each of the
nine rules and three items that draw no flag. The page shows
every flag with its rule, its severity, and the measured
values behind it, plus the rule counts and the bank level
cue statistics.

The flags and the statistics come from the shipped cueaudit
0.1.3 package, run live. A flag is a prompt to review an
item, not proof the item is invalid. A flagged item can
still be a good item.

Privacy design: the page reads only the bundled sample
items. Nothing a visitor does is stored, written to disk,
or logged. No analytics.
"""

import streamlit as st

from demo_core import run_sample_audit

TITLE = "cueaudit, flags for flaws in how multiple choice items are written"

INTRO = (
    "cueaudit audits multiple choice benchmark items for item "
    "writing flaws under nine mechanical rules. This page runs "
    "the checker on the package's own bundled sample bank of "
    "12 items and shows the flags. Each flag names its rule "
    "and its severity, with a short sentence giving the "
    "measured values."
)

NOTE = (
    "Severity is cue when a flag shows a guessing advantage. "
    "It is structural when a flag shows a problem with how "
    "the item is built. Rule R5 flags a word, not a fault: a "
    "negative stem can be the right way to write an item."
)

FOOTER = (
    "cueaudit 0.1.3. Code: "
    "https://github.com/pchi1606/cueaudit. "
    "Install: https://pypi.org/project/cueaudit/. "
    "Also live on Hugging Face Spaces: "
    "https://huggingface.co/spaces/prabhuranga/cueaudit"
)


def main():
    """Render the page and run the audit on load."""
    st.set_page_config(page_title=TITLE)
    st.title(TITLE)
    st.write(INTRO)
    rows, counts_text, stats_text = run_sample_audit()
    st.write(
        "Flags on the 12 sample items "
        f"({sum(1 for r in rows if r['flag'] != 'no flags')} flags):"
    )
    st.table(rows)
    st.text(counts_text)
    st.write(
        "Bank level cue statistics. Key position spread is the "
        "largest key position share minus the smallest. Longest "
        "option edge is the longest option key rate minus the "
        "rate expected by chance with four options, 0.25:"
    )
    st.text(stats_text)
    st.write(NOTE)
    st.write(FOOTER)


if __name__ == "__main__":
    main()
