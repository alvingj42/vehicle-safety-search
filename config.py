import os


# Folder where all NHTSA data will be stored
DATA_FOLDER = "data"


# NHTSA complaint datasets we want to use.
# Together, these give us complaints received
# from 2020 through 2026.
DATASETS = [
    {
        "name": "2020-2024",
        "url": (
            "https://static.nhtsa.gov/odi/ffdd/cmpl/"
            "COMPLAINTS_RECEIVED_2020-2024.zip"
        ),
    },
    {
        "name": "2025-2026",
        "url": (
            "https://static.nhtsa.gov/odi/ffdd/cmpl/"
            "COMPLAINTS_RECEIVED_2025-2026.zip"
        ),
    },
]


MAX_ROWS = None


COLUMN_NAMES = [
    "CMPLID",
    "ODINO",
    "MFR_NAME",
    "MAKETXT",
    "MODELTXT",
    "YEARTXT",
    "CRASH",
    "FAILDATE",
    "FIRE",
    "INJURED",
    "DEATHS",
    "COMPDESC",
    "CITY",
    "STATE",
    "VIN",
    "DATEA",
    "LDATE",
    "MILES",
    "OCCURENCES",
    "CDESCR",
    "CMPL_TYPE",
    "POLICE_RPT_YN",
    "PURCH_DT",
    "ORIG_OWNER_YN",
    "ANTI_BRAKES_YN",
    "CRUISE_CONT_YN",
    "NUM_CYLS",
    "DRIVE_TRAIN",
    "FUEL_SYS",
    "FUEL_TYPE",
    "TRANS_TYPE",
    "VEH_SPEED",
    "DOT",
    "TIRE_SIZE",
    "LOC_OF_TIRE",
    "TIRE_FAIL_TYPE",
    "ORIG_EQUIP_YN",
    "MANUF_DT",
    "SEAT_TYPE",
    "RESTRAINT_TYPE",
    "DEALER_NAME",
    "DEALER_TEL",
    "DEALER_CITY",
    "DEALER_STATE",
    "DEALER_ZIP",
    "PROD_TYPE",
    "REPAIRED_YN",
    "MEDICAL_ATTN",
    "VEHICLES_TOWED_YN",
    "STATE_OF_INCIDENT",
    "VEHICLE_OPERATOR",
]


KEEP_COLUMNS = [
    "ODINO",
    "MAKETXT",
    "MODELTXT",
    "YEARTXT",
    "COMPDESC",
    "CDESCR",
    "PROD_TYPE",
]