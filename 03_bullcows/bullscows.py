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
    word = input(prompt)

    if valid is None:
        return word

    while word not in valid:
        word = input(prompt)

    return word


def inform(format_string: str, bulls: int, cows: int) -> None:
    print(format_string.format(bulls, cows))
