from string import whitespace
from os import environ
from urllib.request import Request, urlopen

with open(".env") as f_env:
    for line in f_env:
        if not line.strip():
            continue
        k, v = line.split('=', maxsplit=1)
        v = v.strip(f"\"'{whitespace}").replace(r'\"', '"').replace(r"\'", "'")
        environ.setdefault(k, v)

SESSION, EMAIL = environ["AOC_SESSION"], environ["EMAIL"]

def get_day_input(day: str) -> list[str]:
    if int(day) > 12:
        raise ValueError("Only goes from days 1-12")
    try:
        with open(f"inputs/{day}.txt") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        req = Request(
            f"https://adventofcode.com/2026/day/{day}/input",
            headers={
                "Cookie": f"session={SESSION}",
                "User-Agent": f"https://github.com by {EMAIL}"
            }
        )

        with urlopen(req) as resp:
            input = resp.read().decode("utf-8")
            with open(f"inputs/{day}.txt", "w") as f:
                f.write(input)
            return input.splitlines()
