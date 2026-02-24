import argparse
import subprocess


def cowsay_cmd(msg, *, e=None, f=None, n=False, extra_args=None):
    cmd = ["cowsay"]

    if not msg:
        cmd.append("Let me say something...")
    else:
        cmd.append(msg)

    if e is not None:
        cmd += ["-e", e]

    if f is not None:
        cmd += ["-f", f]

    if n:
        cmd.append("-n")

    if extra_args:
        cmd += extra_args

    return cmd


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
    subprocess.run(cmd1, check=True)

    cmd2 = cowsay_cmd(
        msg=args.msg2,
        e=args.E,
        f=args.F,
        n=args.N,
        extra_args=rest,
    )
    subprocess.run(cmd2, check=True)


if __name__ == "__main__":
    main()
