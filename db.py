import gspread
from google.oauth2.service_account import Credentials

def connect_db():

    SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        "credentials/credentials.json",
        scopes=SCOPES
    )

    client = gspread.authorize(creds)

    sheet = client.open("WhatsDine_DB").worksheet("Orders")

    return sheet