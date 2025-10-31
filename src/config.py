import os
import logging
from pathlib import Path

import pandas as pd

pd.set_option(
    'display.width', None,
    'display.max_columns', 128,
    'display.max_rows', 128,
    'display.max_colwidth', None,
    "max_colwidth", 32,
)

creds = {}
try:
    with open(Path("../.env"), "r") as file:
        for line in file.readlines():
            key, value = line.split("=")
            creds[key] = value
except FileNotFoundError as e:
    raise FileNotFoundError(
        e,
        "No .env file found at project root. Add 'MCF_API_KEY=CURSEFORGE_API_KEY'. "
        "Generate one at https://console.curseforge.com/#/api-keys"
    )
except Exception as e:
    raise LookupError(e, "Failed to parse .env file.")

api_key = creds.get("MCF_API_KEY", os.getenv("MCF_API_KEY"))
if api_key is None:
    logging.warning("CurseForge API key missing. Define it in .env or as system variable 'MCF_API_KEY'.")
