import sys


def nussinov(seq: str, min_loop: int = 3) -> list[tuple[int, int]]:
    """Return the base pairs of a maximum-pairing RNA secondary structure.

    Positions in the returned pairs are 1-based. The structure contains no
    pseudoknots and every hairpin loop is at least ``min_loop`` bases long.
    """
    pairs = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}
    n = len(seq)

    if n < 2:
        return []

    score = [[0] * n for _ in range(n)]

    for length in range(1, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            best = score[i + 1][j] if i + 1 <= j else 0

            for k in range(i + 1, j):
                best = max(best, score[i][k] + score[k + 1][j])

            if j - i - 1 >= min_loop and (seq[i], seq[j]) in pairs:
                inner = score[i + 1][j - 1] if i + 1 <= j - 1 else 0
                best = max(best, inner + 1)

            score[i][j] = best

    structure: list[tuple[int, int]] = []

    def traceback(i: int, j: int) -> None:
        if i >= j or score[i][j] == 0:
            return

        if i + 1 <= j and score[i + 1][j] == score[i][j]:
            traceback(i + 1, j)
            return

        for k in range(j - 1, i, -1):
            if score[i][k] + score[k + 1][j] == score[i][j]:
                traceback(i, k)
                traceback(k + 1, j)
                return

        if j - i - 1 >= min_loop and (seq[i], seq[j]) in pairs:
            structure.append((i + 1, j + 1))
            traceback(i + 1, j - 1)

    traceback(0, n - 1)
    structure.sort()
    return structure


def format_pairs(structure: list[tuple[int, int]]) -> str:
    """Print base pairs as space-separated 1-based positions."""
    return " ".join(f"{i} {j}" for i, j in structure)


def main() -> None:
    seq = sys.stdin.read().strip().split()
    if not seq:
        return
    print(format_pairs(nussinov(seq[0])))


if __name__ == "__main__":
    main()
