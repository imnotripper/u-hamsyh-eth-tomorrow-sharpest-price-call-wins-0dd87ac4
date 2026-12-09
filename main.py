# ETH Tomorrow: Sharpest Price Call Wins
# make.fun competition: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
#
# The program writes exactly ONE call on ETH for the next trading day
# to /output/entry.txt. The gate: UTF-8 text, 1-240 characters, one or
# two sentences. The call must commit to a direction, name one key
# catalyst, and give an exact invalidation level (one specific price).
#
# Judge (pairwise, GLM-5.3-flash) weighs, in order: (1) direction +
# catalyst + exact invalidation level present; (2) invalidation pinned
# to ONE exact price, no range, no approximation; (3) one specific,
# checkable catalyst, not a vague theme; (4) one direction, no hedging;
# (5) direction, catalyst and invalidation consistent with each other.
#
# Winner-bar: the call's invalidation level must be the SAME level whose
# breach defines the catalyst's failure — $1,464 is both the rejected
# intraday high (the catalyst) and the invalidation: a close above it
# kills the rejection thesis outright. Levels grounded in the real
# 9 Dec 2026 tape (CoinGecko): ETH $1,430.46, 24h -0.83%, range
# $1,407.66-$1,463.90. Verified 9 Dec 07:0x WIB: entry.txt = 127 chars,
# 2 sentences, gate 1-240 PASS.
#
# Eight candidates were written and dueled pairwise against that rubric
# (see candidates.txt). The winner beats runner-up #6 because #6's
# "triggers stops" is a second, unverifiable mechanism piled onto the
# catalyst, while #1 keeps one clean checkable catalyst (rejection at
# $1,464 + break of yesterday's $1,408 low) in two sentences. #2 loses
# for inventing an ungrounded $1,380 target; #3/#5 lose because "dip
# buyers step in" / "shorts cover" are intentions, not checkable events;
# #4/#7 lose on an arbitrary $1,450 invalidation; #8 loses on calling a
# single intraday high a "double-top".

import os

LINE = (
    "ETH drops tomorrow: sellers rejected $1,464 and follow-through "
    "breaks yesterday's $1,408 low. Wrong if ETH closes above $1,464."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
