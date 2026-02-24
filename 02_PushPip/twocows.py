import argparse
import subprocess


def cowsay_cmd(msg, *, e=None, f=None, n=False, extra_args=None):
    cmd = ["cowsay"]

    if e is not None:
        cmd += ["-e", e]

    if f is not None:
        cmd += ["-f", f]

    if n:
        cmd.append("-n")

    if extra_args:
        cmd += extra_args

    cmd.append(msg if msg is not None else "Let me say something...")

    return cmd


def print_horizontal(res1: str, res2: str, *, sep: str = ""):
    l_lines = res1.splitlines()
    r_lines = res2.splitlines()

    h = max(len(l_lines), len(r_lines))
    l_lines = [""] * (h - len(l_lines)) + l_lines
    r_lines = [""] * (h - len(r_lines)) + r_lines

    max_l_len = max((len(line) for line in l_lines), default=0)

    for l_line, r_line in zip(l_lines, r_lines):
        print(f"{l_line:<{max_l_len}}{sep}{r_line}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-e")
    parser.add_argument("-f")
    parser.add_argument("-n", action="store_true")

    parser.add_argument("-E")
    parser.add_argument("-F")
    parser.add_argument("-N", action="store_true")

    parser.add_argument("msg1", nargs="?", default=None)
    parser.add_argument("msg2", nargs="?", default=None)

    args, rest = parser.parse_known_args()

    cmd1 = cowsay_cmd(
        msg=args.msg1,
        e=args.e,
        f=args.f,
        n=args.n,
        extra_args=rest,
    )
    res1 = subprocess.run(cmd1, check=True, capture_output=True, text=True).stdout

    cmd2 = cowsay_cmd(
        msg=args.msg2,
        e=args.E,
        f=args.F,
        n=args.N,
        extra_args=rest,
    )
    res2 = subprocess.run(cmd2, check=True, capture_output=True, text=True).stdout

    print_horizontal(res1, res2)


if __name__ == "__main__":
    main()
