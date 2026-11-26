"""Entry for the pizza-topping-062c6893 bounty."""

import os

ENTRY = "Try our Laundry Day Pizza: the topping is one damp sock, baked low, and it's the only pizza where the smell arrives before the waiter does."


def main():
    output_dir = os.getenv("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    text = ENTRY.strip()
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(text + "\n")
    byte_count = len((text + "\n").encode("utf-8"))
    if byte_count == 0 or byte_count > 200:
        raise SystemExit(1)
    print(os.path.abspath(output_path))

if __name__ == "__main__":
    main()
