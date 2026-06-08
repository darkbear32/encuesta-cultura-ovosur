import gspread
from google.oauth2.service_account import Credentials
import streamlit as st

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

def conectar_google_sheet():

# Conectar a Google Sheets usando las credenciales del servicio

    credenciales = Credentials.from_service_account_info(
        st.secrets["gcp_service_account"],
        scopes=SCOPES
    )

    cliente = gspread.authorize(
        credenciales
    )

    hoja = cliente.open(
        "Encuesta Cultura Ovosur"
    ).sheet1

    return hoja


def guardar_respuestas(registro):

    hoja = conectar_google_sheet()

    hoja.append_row(
        list(registro.values()),
        value_input_option="USER_ENTERED"
    )