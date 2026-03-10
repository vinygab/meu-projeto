import sys
from rich import print
from time import sleep

lines = [
    ("Don't you give me up", 0.09),
    ("Please, don't give up", 0.09),
    ("Honey, I belong", 0.08),
    ("With you and only you", 0.07),
    ("baby", 0.2),
    ("Only u, my girl", 0.06),
    ("Only u, babe", 0.06),
    ("Only u, darling", 0.06),
    ("Only u, babe", 0.06),
    ("Only u, my girl", 0.062),
    ("Only u, babe", 0.062),
    ("Only u, darling", 0.062),
    ("Only you", 0.06)
]

delays = [0.85, 0.75, 1, 1, 0.5, 0.4, 0.4, 0.4, 0.4, 0.6, 1.2, 0.9, 1]

def printLyrics():
    for i, (line, char_delay) in enumerate(lines):
        for char in line:
            print(f"[pale_turquoise4]{char}[/pale_turquoise4]", end="")
            sys.stdout.flush()
            sleep(char_delay)
        print()
        sleep(delays[i])

printLyrics()