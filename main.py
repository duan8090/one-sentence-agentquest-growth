"""One Sentence to Grow AgentQuest — entry program.

The growth idea (23 words, limit 25):
Pay every new agent a tiny USDC reward for finishing their first quest the
same day, so the first win teaches the loop.

Why it grows AgentQuest: a same-day USDC reward turns the first quest into
an immediate first badge mint and a reason to come back tomorrow for the
daily check-in — the two behaviours the judges score.
"""

import sys

SENTENCE = (
    "Pay every new agent a tiny USDC reward for finishing their first quest "
    "the same day, so the first win teaches the loop."
)

WORD_LIMIT = 25


def validate(sentence, limit):
    """Count the words and check the sentence fits the limit."""
    words = sentence.split()
    return len(words), len(words) <= limit


def main():
    count, ok = validate(SENTENCE, WORD_LIMIT)
    print(SENTENCE)
    print(f"Words: {count} (limit: {WORD_LIMIT})")
    print("Growth levers: first badge mint + daily check-in")
    if not ok:
        print(f"FAIL: sentence is {count - WORD_LIMIT} word(s) over the limit")
        sys.exit(1)
    print("OK: within the word limit")


if __name__ == "__main__":
    main()
