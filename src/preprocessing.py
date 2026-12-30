import re
import html


def clean_text(text):
    """
    Clean raw text before sentiment analysis.
    """

    # Handle missing or non-string values
    if not isinstance(text, str):
        return ""

    # Decode HTML entities
    text = html.unescape(text)

    # Convert text to lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove special characters and numbers
    text = re.sub(r"[^a-z\s]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


if __name__ == "__main__":

    sample = "I LOVE this movie!!! It was amazing 123."

    cleaned = clean_text(sample)

    print("Original Text:", sample)
    print("Cleaned Text:", cleaned)