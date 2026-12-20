import os

TEXT = "I'm out of office until Monday; my notifications are in witness protection, so if it's urgent, please panic quietly."

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w") as f:
    f.write(TEXT)
