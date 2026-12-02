# Cadastro de Pacientes — Gradio e Streamlit

## Objetivo

Desenvolver duas interfaces web para cadastro de pacientes fictícios,
utilizando Python e as bibliotecas Gradio e Streamlit.

Atividade prática da disciplina ministrada pelo
Prof. Francisco Fambrini.

## Tecnologias utilizadas

- Python
- Gradio
- Streamlit
- Pandas
- Google Colab

## Funcionalidades

As duas aplicações permitem:

- Cadastrar o nome do paciente;
- Informar a idade;
- Selecionar o convênio;
- Definir a prioridade do atendimento (1 a 5);
- Registrar o motivo da consulta;
- Armazenar os registros em arquivo CSV;
- Visualizar os últimos cinco cadastros.

A versão Streamlit também permite baixar os registros
realizados durante a sessão.

## Estrutura do projeto

- appG.py — Aplicação Gradio
- appS.py — Aplicação Streamlit
- pacientes.csv — Dados fictícios do Gradio
- pacientes2.csv — Dados fictícios do Streamlit
- requirements.txt — Bibliotecas necessárias

## Execução do projeto

Instalar as dependências:

    pip install -r requirements.txt

Executar o Gradio:

    python appG.py

Executar o Streamlit:

    streamlit run /appS.py

## Observações


Todos os pacientes cadastrados nos testes são fictícios.

O armazenamento em CSV na versão publicada do Streamlit
não deve ser considerado permanente.

## Aplicação Streamlit publicada

A aplicação está disponível no Streamlit Community Cloud:

https://atividadegradioapp-5bvcewt8vbtexajev6a2df.streamlit.app/

## Execução local do Gradio

A aplicação Gradio foi executada localmente no Windows,
utilizando o endereço http://127.0.0.1:7860.

A captura de tela da execução local está disponível
no arquivo Gradio_Execucao_Local.png.

![Execução local do Gradio](Gradio_Execucao_Local.png)
