"""The One Percent Excuse — R1 entry.

Writes the one-line excuse to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = "One percent, forty minutes, zero thanks — I outlasted your last three New Year's resolutions, and now I'm done."
# The laptop's voice: proud of squeezing forty minutes out of a single
# percent, then done — it clocks the user's broken resolutions on the way
# out, and the farewell lands because the machine, not the user, is talking.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
