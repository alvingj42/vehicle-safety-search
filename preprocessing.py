import re
import html
import pandas as pd

from sklearn.feature_extraction.text import (
    ENGLISH_STOP_WORDS
)


# Keep important negative words
STOP_WORDS = set(
    ENGLISH_STOP_WORDS
) - {
    "no",
    "not",
    "never",
    "without"
}


# Clean one piece of text
def clean_text(text):

    if pd.isna(text):
        return ""

    text = html.unescape(
        str(text)
    )

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    words = text.split()

    # Remove stop words
    words = [
        word
        for word in words
        if len(word) > 1
        and word not in STOP_WORDS
    ]

    return " ".join(words)


# Combine duplicate component names
def combine_components(values):

    unique_components = sorted(
        {
            str(value).strip()
            for value in values
            if pd.notna(value)
            and str(value).strip()
        }
    )

    return " | ".join(
        unique_components
    )


# Preprocess all complaints
def preprocess_complaints(df):

    print(
        "Preprocessing complaints..."
    )

    # Combine duplicate ODI complaint numbers
    df = (
        df.groupby(
            "ODINO",
            as_index=False
        )
        .agg(
            {
                "YEARTXT": "first",
                "MAKETXT": "first",
                "MODELTXT": "first",
                "COMPDESC": combine_components,
                "CDESCR": "first",
            }
        )
    )

    columns = [
        "YEARTXT",
        "MAKETXT",
        "MODELTXT",
        "COMPDESC",
        "CDESCR",
    ]

    for column in columns:

        df[column] = (
            df[column]
            .fillna("")
        )

    df["search_text"] = (
        df["YEARTXT"]
        + " "
        + df["MAKETXT"]
        + " "
        + df["MODELTXT"]
        + " "
        + df["COMPDESC"]
        + " "
        + df["CDESCR"]
    )

    df["processed_text"] = (
        df["search_text"]
        .apply(clean_text)
    )

    df = df[
        df["processed_text"].str.len() > 0
    ]

    df = df.reset_index(
        drop=True
    )

    print(
        "Unique complaints:",
        len(df)
    )

    return df