# One-line review of Monday for the make.fun entry.
import os

LINE = "Monday was a software update I didn't ask for: it restarted my weekend, moved every button, and still asked for a five-star review."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
