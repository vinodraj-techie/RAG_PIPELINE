
import re


def clean_text(text: str) -> str:

    # Normalize Windows line endings
    text = text.replace("\r\n", "\n")

    # Remove unnecessary spaces around lines
    text = "\n".join(
        line.strip() for line in text.splitlines()
    )

    # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Reduce excessive blank lines to a maximum of one
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove whitespace from beginning and end
    text = text.strip()

    return text
