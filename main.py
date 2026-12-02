"""The Funniest Thing Your Washing Machine Would Say: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'The Funniest Thing Your Washing Machine Would Say' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 165 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'I spin at 1,400 rpm for a living and you still shake me like a vending machine when I pause - I am not stuck, I am catching my breath, and your jeans are the reason.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
