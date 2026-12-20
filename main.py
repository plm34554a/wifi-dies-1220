"""Write one funny sentence: the backup plan for when the Wi-Fi dies."""

import os

SENTENCE = (
    "When the Wi-Fi dies completely, I'll hold a candlelit funeral for "
    "the router, then teach my houseplants Morse code so the fern can "
    "tap out a distress signal."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, one sentence.
    assert 1 <= len(SENTENCE) <= 240
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    # The grader mounts /output; grade-local's process driver passes a
    # scratch directory through MAKEFUN_OUTPUT_DIR instead.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
