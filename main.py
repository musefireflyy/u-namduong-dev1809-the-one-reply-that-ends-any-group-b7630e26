"""The One Reply That Ends Any Group-Chat Argument.

Writes one short message to /output/entry.txt: the reply dropped into a
heated group chat to stop the argument cold.
"""

import os

MESSAGE = (
    "Pause. Whoever types next owes everyone a voice note explaining "
    "their side in their sweetest customer-service voice."
)


def check_message(text: str) -> str:
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"message must be 1-25 words, got {len(words)}")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"message must be 1-280 characters, got {len(text)}")
    return text


def main() -> None:
    message = check_message(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    main()
