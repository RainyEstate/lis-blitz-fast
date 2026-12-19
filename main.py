import os
from bisect import bisect_left


def solve(data):
    it = iter(data)
    nxt = it.__next__
    t = nxt()
    out = []
    bl = bisect_left
    for _ in range(t):
        n = nxt()
        tails = []
        append = tails.append
        last = None
        for _ in range(n):
            x = nxt()
            if last is None or x > last:
                append(x)
                last = x
            else:
                j = bl(tails, x)
                tails[j] = x
                if j == len(tails) - 1:
                    last = x
        out.append(str(len(tails)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = map(int, f.read().split())
    result = solve(data)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
