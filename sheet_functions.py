import gspread
from google.oauth2.service_account import Credentials
import pandas as pd
import numpy as np
import os

SERVICE_ACCOUNT_FILE =   # hold the API key for used google service account
used_APIs = ["https://www.googleapis.com/auth/spreadsheets",
             "https://www.googleapis.com/auth/drive"]  # hold api premited to be used in the script (google drive,google sheet) APIs


def authorize_service_account():  # function authorize the script client and return client object
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE,
                                                  scopes=used_APIs)  # store account credintals returned from (from_service_account_file) function from authentication library
    client = gspread.authorize(
        creds)  # hold the client object returned form (gspred.authorize) which allow the script to interact with the spread sheet
    return client


def read_sheet(sheet_url, client,
               header_names):  # function that read the spread sheet and handle expected and unexpected errors
    try:
        sheet = client.open_by_url(sheet_url).sheet1  # open the first worksheet spread sheet
        data = sheet.get_all_values()  # store all data in the spread sheet as a list of lists
        print("\n Data was read successfully :)")
        write_in_csv(data, header_names)
        return True
    except gspread.exceptions.SpreadsheetNotFound:  # handles sheet access errors
        print("\n Error: Service account does not have access to this sheet!")
        return False
    except Exception as e:  # handles unexpected errors and print the error code
        print(f"\n An unexpected error occurred: {e}")
        return False


def get_new_data(sheet_url, client, last_data, header_names):
    sheet = client.open_by_url(sheet_url).sheet1
    current_row = sheet.row_count
    if current_row >last_data:
        new_rows = sheet.get(f'{last_data + 1}:{current_row}')
        write_in_csv(new_rows, header_names)
    else:
        print("no new data")
        return


def write_in_csv(content, header_names):
    transformed_x = []

    for item in content:
        # Combine date and time
        combined_datetime = f"{item[0]} {item[1]}"

        # Convert remaining values to float
        rest_as_float = [
            float(val) if val != '' else 0.0
            for val in item[2:]
        ]

        new_item = [combined_datetime] + rest_as_float
        transformed_x.append(new_item)

    df = pd.DataFrame(transformed_x, columns=header_names)


    # Check if file already exists

    # Append without deleting old data
    df.to_csv("table_output.csv",                 # append mode
        index=False,   # write header only if file doesn't exist
    )


def get_column(column_name):  # function to get column by its name
    column = pd.read_csv("table_output.csv")[column_name].to_list()
    return column