import re
import html


def clean_text(text):

    text = html.unescape(str(text))

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Replace URLs
    text = re.sub(
        r"https?://\S+|www\.\S+",
        " URLTOKEN ",
        text,
        flags=re.IGNORECASE
    )

    # Replace email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        " EMAILTOKEN ",
        text
    )

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip().lower()


def prepare_job_text(
    title,
    company_profile,
    description,
    requirements,
    benefits
):

    text_fields = [
        title,
        company_profile,
        description,
        requirements,
        benefits
    ]

    combined_text = " ".join(
        str(value) if value else ""
        for value in text_fields
    )

    return clean_text(combined_text)
