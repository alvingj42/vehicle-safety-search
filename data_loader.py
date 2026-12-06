import os
import zipfile
import requests
import pandas as pd

from config import (
    DATASETS,
    DATA_FOLDER,
    MAX_ROWS,
    COLUMN_NAMES,
    KEEP_COLUMNS,
)


#download an NHTSA complaint dataset
def download_dataset(dataset):
    dataset_name = dataset["name"]
    dataset_url = dataset["url"]

    # Give each dataset its own folder.
    dataset_folder = os.path.join(
        DATA_FOLDER,
        dataset_name
    )

    os.makedirs(
        dataset_folder,
        exist_ok=True
    )

    zip_path = os.path.join(
        dataset_folder,
        "complaints.zip"
    )

    if not os.path.exists(zip_path):

        print(
            f"Downloading NHTSA complaints "
            f"for {dataset_name}..."
        )

        response = requests.get(
            dataset_url,
            stream=True,
            timeout=120
        )

        response.raise_for_status()

        with open(zip_path, "wb") as file:

            for chunk in response.iter_content(
                chunk_size=1024 * 1024
            ):

                if chunk:
                    file.write(chunk)

        print(
            f"Finished downloading {dataset_name}."
        )

    else:

        print(
            f"{dataset_name} ZIP already exists. "
            f"Skipping download."
        )

    # if the dataset folder already contains a TXT file, we can skip extraction
    txt_files = [
        os.path.join(
            dataset_folder,
            file_name
        )
        for file_name in os.listdir(
            dataset_folder
        )
        if file_name.lower().endswith(".txt")
    ]


    # if the dataset folder does not contain a TXT file, we need to extract the ZIP file
    if not txt_files:

        print(
            f"Extracting {dataset_name}..."
        )

        with zipfile.ZipFile(
            zip_path,
            "r"
        ) as zip_file:

            zip_file.extractall(
                dataset_folder
            )

        txt_files = [
            os.path.join(
                dataset_folder,
                file_name
            )
            for file_name in os.listdir(
                dataset_folder
            )
            if file_name.lower().endswith(".txt")
        ]


    if not txt_files:

        raise FileNotFoundError(
            f"Could not find complaint text "
            f"file for {dataset_name}."
        )


    complaint_file = max(
        txt_files,
        key=os.path.getsize
    )

    return complaint_file


# load one NHTSA complaint file into pandas
def load_complaints(file_path):
    """
    Load one NHTSA complaint file into pandas.
    """

    df = pd.read_csv(
        file_path,

        sep="\t",

        header=None,

        names=COLUMN_NAMES,

        usecols=KEEP_COLUMNS,

        dtype=str,

        encoding="latin-1",

        on_bad_lines="skip",

        nrows=MAX_ROWS,
    )


    # keep only vehicle complaints (PROD_TYPE == "V")
    df = df[
        df["PROD_TYPE"] == "V"
    ].copy()


    df = df.dropna(
        subset=[
            "ODINO",
            "CDESCR"
        ]
    )

    df = df[
        df["CDESCR"].str.strip() != ""
    ]

    return df

def load_all_complaints():

    all_dataframes = []


    for dataset in DATASETS:

        print(
            "\n------------------------------------"
        )

        print(
            f"Processing {dataset['name']}"
        )

        print(
            "------------------------------------"
        )


        complaint_file = download_dataset(
            dataset
        )


        df = load_complaints(
            complaint_file
        )


        print(
            f"Vehicle complaint rows "
            f"from {dataset['name']}: "
            f"{len(df):,}"
        )


        all_dataframes.append(
            df
        )


    # Combine 2020-2024 + 2025-2026
    complaints = pd.concat(
        all_dataframes,
        ignore_index=True
    )


    print(
        "\n===================================="
    )

    print(
        "Combined vehicle complaint rows:",
        f"{len(complaints):,}"
    )

    print(
        "===================================="
    )


    return complaints