"""Copy the entry picture to /output/entry.png.

The picture is a 1024x1024 PNG under the 1 MiB gate: a cat cashier
on the night shift, paw on the scanner, deadpan at 3 a.m.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
