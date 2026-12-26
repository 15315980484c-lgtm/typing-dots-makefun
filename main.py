"""One-liner entry: funniest thought watching someone type, then stop."""

LINE = "Those dots typed for 40 seconds then vanished — my ex definitely deleted 'I miss you' and went back to liking gym selfies instead."


def main():
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except Exception:
        try:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    main()
