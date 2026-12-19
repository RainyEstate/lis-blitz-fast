import os
from bisect import bisect_left


def solve(data):
    it = iter(data)
    t = next(it)
    out = []
    bl = bisect_left
    for _ in range(t):
        n = next(it)
        tails = []
        append = tails.append
        for _ in range(n):
            x = next(it)
            if not tails or x > tails[-1]:
                append(x)
            else:
                tails[bl(tails, x)] = x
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
