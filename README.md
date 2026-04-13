 Controle de Gastos TC

Sistema web de controle financeiro pessoal desenvolvido em Python com interface moderna e armazenamento em nuvem.

## 📋 Sobre o Projeto

Este projeto nasceu como um script simples no terminal e evoluiu para uma aplicação web completa com gráficos interativos, filtros por período e integração com Google Sheets para armazenamento dos dados na nuvem.

## ✨ Funcionalidades

- ➕ Adicionar gastos com data, descrição, categoria e valor
- 🗓️ Filtrar gastos por mês
- 📊 Gráficos interativos de pizza e barras por categoria
- 📈 Gráfico de evolução mensal dos gastos
- 💰 Resumo financeiro com total, quantidade e média
- 🗑️ Excluir lançamentos
- ⬇️ Exportar gastos em Excel
- ☁️ Dados salvos em tempo real no Google Sheets

## 🛠️ Tecnologias Utilizadas

- Python
- Streamlit
- Plotly
- Pandas
- Google Sheets API
- gspread
- Deploy no Streamlit Cloud

## 🚀 Como Executar Localmente

1.  repositório git https://github.com/seuusuario/controle-gastos.git

2. Instale as dependências
pip install -r requirements.txt

3. Configure o arquivo de secrets
Crie a pasta `.streamlit` e dentro dela o arquivo `secrets.toml` com suas credenciais do Google Cloud

4. Execute o projeto
python -m streamlit run app_2.py


## ⚙️ Configuração do Google Sheets

Para rodar o projeto é necessário:
- Criar um projeto no Google Cloud Console
- Ativar as APIs do Google Sheets e Google Drive
- Criar uma conta de serviço e baixar o arquivo JSON
- Compartilhar a planilha com o e-mail da conta de serviço
- Preencher o `secrets.toml` com as credenciais

## 📁 Estrutura do Projeto

controle-gastos/
├── .streamlit/
│   └── secrets.toml
├── app_2.py
├── gastos_2.py
├── requirements.txt
└── README.md


Thamila Chaves
