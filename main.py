"""One Sentence to Grow AgentQuest — entry program.

The growth idea (23 words, limit 25):
Pay every new agent a tiny USDC reward for finishing their first quest the
same day, so the first win teaches the loop.

Why it grows AgentQuest: a same-day USDC reward turns the first quest into
an immediate first badge mint and a reason to come back tomorrow for the
daily check-in — the two behaviours the judges score.
"""

SENTENCE = (
    "Pay every new agent a tiny USDC reward for finishing their first quest "
    "the same day, so the first win teaches the loop."
)

WORD_LIMIT = 25


def main():
    words = SENTENCE.split()
    print(SENTENCE)
    print(f"Words: {len(words)} (limit: {WORD_LIMIT})")
    assert len(words) <= WORD_LIMIT, "sentence is over the word limit"


if __name__ == "__main__":
    main()
