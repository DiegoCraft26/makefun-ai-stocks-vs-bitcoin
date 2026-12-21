import os
import sys

LINE = "Bitcoin beats AI stocks over the next 12 months: AI is swapping tomorrow's cash flow for today's GPUs; Bitcoin never dilutes—when liquidity returns, scarcity gets paid first."


def main() -> None:
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = "/output/entry.txt"
        os.makedirs("/output", exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(LINE)


if __name__ == "__main__":
    main()
