
import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Cadastro de Pacientes",
    layout="centered"
)

st.title("Cadastro de Pacientes")
st.write("Sistema de cadastro para recepção de consultório médico")

# Arquivo de armazenamento
ARQUIVO_CSV = "pacientes2.csv"

COLUNAS = [
    "timestamp",
    "nome",
    "idade",
    "convenio",
    "prioridade",
    "motivo"
]

# Inicializar os dados da sessão
if "pacientes" not in st.session_state:
    st.session_state.pacientes = pd.DataFrame(columns=COLUNAS)

# Formulário de cadastro
with st.form("cadastro", clear_on_submit=True):

    nome = st.text_input("Nome do paciente")

    idade = st.number_input(
        "Idade",
        min_value=0,
        max_value=120,
        step=1
    )

    convenio = st.selectbox(
        "Convênio",
        [
            "Particular",
            "Unimed",
            "Bradesco Saúde",
            "SulAmérica",
            "Outro"
        ]
    )

    prioridade = st.slider(
        "Prioridade do atendimento (5 = urgente)",
        min_value=1,
        max_value=5,
        value=1
    )

    motivo = st.text_area(
        "Motivo da consulta / observações"
    )

    enviado = st.form_submit_button("Cadastrar")

# Processar o cadastro
if enviado:

    if not nome.strip():
        st.error("Por favor, informe o nome do paciente.")

    else:
        nova_linha = {
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "nome": nome.strip(),
            "idade": idade,
            "convenio": convenio,
            "prioridade": prioridade,
            "motivo": motivo
        }

        novo = pd.DataFrame([nova_linha])

        # Salvar na sessão
        st.session_state.pacientes = pd.concat(
            [st.session_state.pacientes, novo],
            ignore_index=True
        )

        # Salvar no arquivo CSV
        novo.to_csv(
            ARQUIVO_CSV,
            mode="a" if os.path.exists(ARQUIVO_CSV) else "w",
            header=not os.path.exists(ARQUIVO_CSV),
            index=False
        )

        st.success("Paciente cadastrado com sucesso!")

# Mostrar últimos pacientes
st.subheader("Últimos pacientes cadastrados")

st.dataframe(
    st.session_state.pacientes.tail(5),
    use_container_width=True
)

# Preparar CSV para download
csv = st.session_state.pacientes.to_csv(
    index=False
).encode("utf-8-sig")

# Botão para baixar os dados
st.download_button(
    label="Baixar CSV",
    data=csv,
    file_name="pacientes2.csv",
    mime="text/csv"
)
