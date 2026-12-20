"""Toddler bedtime negotiation, delivered as one printed line."""

import os


def bargaining_chip():
    # Toddler maths: two closed eyes must surely count as two sleeps,
    # and two sleeps obviously earn a double pancake payout.
    offer = "One more story, then I'll close BOTH eyes"
    payoff = "that's two sleeps, so tomorrow I get double pancakes."
    return f"{offer} - {payoff}"


# The parent gets bedtime; the toddler gets breakfast leverage. Fair trade.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(bargaining_chip() + "\n")


if __name__ == "__main__":
    main()
