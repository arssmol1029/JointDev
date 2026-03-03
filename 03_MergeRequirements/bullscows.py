import argparse
import random
import urllib.request
import cowsay

from typing import Callable
from collections import Counter


def bullscows(guess: str, secret: str) -> tuple[int, int]:
    guess_counter = Counter(guess)
    secret_counter = Counter(secret)

    bulls_count = sum([c1 == c2 for c1, c2 in zip(guess, secret)])
    cows_count = (
        sum(
            [
                count
                for _, count in (
                    secret_counter - (secret_counter - guess_counter)
                ).items()
            ]
        )
        - bulls_count
    )

    return (bulls_count, cows_count)


def ask(prompt: str, valid: list[str] | None = None) -> str:
    print(cowsay.cowsay(prompt))
    word = input()

    if valid is None:
        return word

    while word not in valid:
        word = input(prompt)

    return word


def inform(format_string: str, bulls: int, cows: int) -> None:
    print(cowsay.cowsay(format_string.format(bulls, cows)))


def gameplay(
    ask: Callable, inform: Callable, bullscows: Callable, words: list[str]
) -> int:
    secret = random.choice(words)

    attempts = 0
    b, c = 0, 0

    while b != len(secret):
        b, c = bullscows(guess=ask("Введите слово: ", words), secret=secret)
        inform("Быки: {}, Коровы: {}", b, c)
        attempts += 1

    return attempts


def main() -> None:
    parser = argparse.ArgumentParser()

    parser.add_argument("dict")
    parser.add_argument("len", nargs="?", default=5, type=int)

    args = parser.parse_args()

    words = []

    if args.dict.startswith("http://") or args.dict.startswith("https://"):
        with urllib.request.urlopen(args.dict) as response:
            words = response.read().decode("utf-8").split()
    else:
        with open(args.dict, "r") as file:
            words = file.read().split()

    words = [word for word in words if len(word) == args.len]

    gameplay(ask, inform, bullscows, words)


if __name__ == "__main__":
    main()
