import pandas as pd
import os
from datetime import datetime

EXCEL_FILE_MAIN = "output.xlsx"
EXCEL_FILE_CUSTOM = "output_custom.xlsx"

COLUMNS = [
    "Sana", "Status", "Summa", "Turi",
    "Texnika nomi", "Egasi", "Telefon raqami",
    "Qabul qiluvchi", "Bajaruvchi",
    "Ta'mirlangan qismi", "Rasxod", "To'lov turi"
]

def save_to_excel(data: dict):
    new_columns = list(data.keys())

    if all(any(key.lower() in col.lower() for col in COLUMNS) for key in new_columns):
        row_data = {col: "" for col in COLUMNS}
        if "Sana" not in data or not data.get("Sana"):
            data["Sana"] = datetime.today().strftime("%d.%m.%Y")
        for key, value in data.items():
            for col in COLUMNS:
                if key.lower() in col.lower():
                    row_data[col] = value

        new_row_df = pd.DataFrame([row_data], columns=COLUMNS)

        if os.path.exists(EXCEL_FILE_MAIN):
            existing_df = pd.read_excel(EXCEL_FILE_MAIN, engine="openpyxl")
            updated_df = pd.concat([existing_df, new_row_df], ignore_index=True)
        else:
            updated_df = new_row_df

        updated_df.to_excel(EXCEL_FILE_MAIN, index=False)
        return EXCEL_FILE_MAIN
    else:
        new_row_df = pd.DataFrame([data])
        if os.path.exists(EXCEL_FILE_CUSTOM):
            existing_df = pd.read_excel(EXCEL_FILE_CUSTOM, engine="openpyxl")
            for col in new_row_df.columns:
                if col not in existing_df.columns:
                    existing_df[col] = ""
            for col in existing_df.columns:
                if col not in new_row_df.columns:
                    new_row_df[col] = ""
            new_row_df = new_row_df[existing_df.columns]
            updated_df = pd.concat([existing_df, new_row_df], ignore_index=True)
        else:
            updated_df = new_row_df
        updated_df.to_excel(EXCEL_FILE_CUSTOM, index=False)
        return EXCEL_FILE_CUSTOM
