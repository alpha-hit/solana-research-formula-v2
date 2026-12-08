#!/usr/bin/env python3
"""Daily Solana research formula.

Five factors, each scored 0-100, combined with fixed weights into a
single daily score out of 100. Deterministic, standard library only.
"""

from decimal import Decimal, ROUND_HALF_UP

FACTORS = [
    ("volume", "0.30", 78),   # 24h trading volume strength
    ("holders", "0.25", 64),  # holder growth and distribution
    ("dev", "0.20", 82),      # developer activity on Solana repos
    ("social", "0.15", 55),   # social buzz, still warming up
    ("TVL", "0.10", 71),      # total value locked across Solana DeFi
]

VERDICT = "worth a closer look before the crowd notices."


def daily_score(factors):
    """Weighted mean of the factor scores, half-up to one decimal.

    Decimal math is used so 71.15 rounds to 71.2, as a human
    reading the formula would expect, instead of the 71.1 that
    binary floats and banker's rounding would give.
    """
    total = sum(Decimal(weight) * value for _name, weight, value in factors)
    return total.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def main():
    score = daily_score(FACTORS)
    terms = " + ".join(
        f"{Decimal(weight):.2f} x {name} ({value})"
        for name, weight, value in FACTORS
    )
    print(f"Daily Solana score = {terms} = {score:.1f}/100: {VERDICT}")


if __name__ == "__main__":
    main()
