import gradio as gr
import pandas as pd
import os
from datetime import datetime

# Nome do arquivo onde serão armazenados os pacientes
ARQUIVO_CSV = "pacientes.csv"

# Colunas do arquivo
COLUNAS = [
    "timestamp",
    "nome",
    "idade",
    "convenio",
    "prioridade",
    "motivo"
]

# Função para cadastrar pacientes
def cadastrar_paciente(nome, idade, convenio, prioridade, motivo):

    # Verificar se os campos obrigatórios foram preenchidos
    if not nome or not nome.strip():
        return "Por favor, informe o nome do paciente.", pd.DataFrame(columns=COLUNAS)

    if idade is None or idade < 0 or idade > 120 or not float(idade).is_integer():
        return "Informe uma idade válida entre 0 e 120 anos.", pd.DataFrame(columns=COLUNAS)

    if not convenio:
        return "Por favor, selecione o convênio.", pd.DataFrame(columns=COLUNAS)

    # Criar registro do paciente
    linha = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nome": nome.strip(),
        "idade": int(idade),
        "convenio": convenio,
        "prioridade": int(prioridade),
        "motivo": motivo
    }

    # Converter o registro em DataFrame
    novo = pd.DataFrame([linha], columns=COLUNAS)

    # Salvar no arquivo CSV
    if os.path.exists(ARQUIVO_CSV):
        novo.to_csv(
            ARQUIVO_CSV,
            mode="a",
            header=False,
            index=False
        )
    else:
        novo.to_csv(
            ARQUIVO_CSV,
            mode="w",
            header=True,
            index=False
        )

    # Mostrar os últimos cinco pacientes cadastrados
    tabela = pd.read_csv(ARQUIVO_CSV).tail(5)

    return "Paciente cadastrado com sucesso!", tabela


# Construção da interface Gradio
with gr.Blocks() as demo:

    gr.Markdown("# Cadastro de Pacientes")
    gr.Markdown("Sistema de cadastro para recepção de consultório médico")

    nome = gr.Textbox(
        label="Nome do paciente"
    )

    idade = gr.Number(
        label="Idade",
        minimum=0,
        maximum=120,
        precision=0
    )

    convenio = gr.Dropdown(
        choices=[
            "Particular",
            "Unimed",
            "Bradesco Saúde",
            "SulAmérica",
            "Outro"
        ],
        label="Convênio"
    )

    prioridade = gr.Slider(
        minimum=1,
        maximum=5,
        step=1,
        value=1,
        label="Prioridade do atendimento (5 = urgente)"
    )

    motivo = gr.Textbox(
        label="Motivo da consulta / observações",
        lines=3
    )

    botao = gr.Button("Cadastrar", variant="primary")

    saida_msg = gr.Textbox(
        label="Status do cadastro",
        interactive=False
    )

    tabela = gr.Dataframe(
        label="Últimos pacientes cadastrados",
        interactive=False
    )

    # Ação do botão
    botao.click(
        fn=cadastrar_paciente,
        inputs=[nome, idade, convenio, prioridade, motivo],
        outputs=[saida_msg, tabela]
    )

# Executar aplicativo no Google Colab
demo.launch(share=True, inline=True)
