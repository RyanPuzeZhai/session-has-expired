"""Your Session Has Expired: The One-Line Version That Hurts (make.fun)."""

import os

LINE = (
    "Your session has expired for your security. Please log in again, "
    "re-enter the code we just sent, and pretend the 47 minutes of work "
    "behind this popup never existed."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: Your Session Has Expired
