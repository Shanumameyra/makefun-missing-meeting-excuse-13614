# SPDX-License-Identifier: MIT
import os

LINE = "Sorry, I remembered at 9:47, panicked, and spent the meeting composing this exact sentence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
