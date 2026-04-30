import streamlit as st
from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
scope = ["https://www.googleapis.com/auth/spreadsheets",
         "https://www.googleapis.com/auth/drive"]

import json

creds_dict = json.loads(st.secrets["google"]["json"])

creds = Credentials.from_service_account_info(
    creds_dict,
    scopes=scope
)

client = gspread.authorize(creds)

sheet = client.open("Candidatos - Triagem").sheet1

st.title("Triagem de Candidatos")
st.subheader("Coordenador de Vendas")

nome = st.text_input("Nome completo")

formacao = st.selectbox("Formação", [
    "Administração", "Marketing", "Gestão Comercial", "Outra"
])

exp_comercial = st.selectbox("Experiência comercial", [
    "4 ou menos", "mais de 5 anos"
])

lideranca = st.selectbox("Experiência em liderança", [
    "menos que 2 anos", "2 ou mais anos"
])

ingles = st.selectbox("Inglês", [
    "básico", "intermediário", "avançado"
])

excel = st.selectbox("Excel", [
    "básico", "intermediário", "avançado"
])

crm = st.selectbox("Conhecimento em CRM", [
    "sim", "não"
])

if st.button("Enviar avaliação"):
    pontos = 0

    if formacao in ["Administração", "Marketing", "Gestão Comercial"]:
        pontos += 20

    if exp_comercial == "mais de 5 anos":
        pontos += 20

    if lideranca == "2 ou mais anos":
        pontos += 20

    if ingles == "avançado":
        pontos += 15
    elif ingles == "intermediário":
        pontos += 10
    elif ingles == "básico":
        pontos += 5

    if excel == "avançado":
        pontos += 15
    elif excel == "intermediário":
        pontos += 10
    elif excel == "básico":
        pontos += 5

    if crm == "sim":
        pontos += 10

    if pontos >= 80:
        classificacao = "Forte"
    elif pontos >= 60:
        classificacao = "Médio"
    else:
        classificacao = "Fraco"
    if pontos >= 80:
        classificacao = "Forte"
    elif pontos >= 60:
        classificacao = "Médio"
    else:
        classificacao = "Fraco"

    sheet.append_row([
        datetime.now().strftime("%d/%m/%Y %H:%M"),
        nome,
        formacao,
        exp_comercial,
        lideranca,
        ingles,
        excel,
        crm,
        pontos,
        classificacao
    ])

    st.success("Candidatura recebida e salva na planilha!")

    with open("candidatos.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(
            f"{datetime.now()} | {nome} | {formacao} | Comercial: {exp_comercial} | "
            f"Liderança: {lideranca} | Inglês: {ingles} | Excel: {excel} | "
            f"CRM: {crm} | Pontos: {pontos} | {classificacao}\n"
        )

    st.success("Resposta enviada com sucesso!")
