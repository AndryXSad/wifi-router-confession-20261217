import os

# Candidates considered (one line, deadpan, specific router grudge):
# - the neighbour-stealing-me confession, ending in forced conversation
# - the smart-fridge / doorbell / 3 a.m. search-history confession
# - the buffering-wheel-is-a-moon confession
# The winner below names an exact nightly time, the worst possible
# moment (the plot twist), and an absurd workload no router should
# have to carry unpaid: a movie, a baby monitor, and a whole wedding.

LINE = (
    "I die every night at 11:47, right at the plot twist, because "
    "nobody pays me enough to carry your movie, your baby monitor, "
    "and your neighbor's entire wedding."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
