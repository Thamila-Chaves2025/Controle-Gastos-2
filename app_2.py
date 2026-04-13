import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from io import BytesIO
from gastos_2 import (
    carregar_dados,
    adicionar_gasto,
    excluir_gasto,
    resumo_por_categoria,
    resumo_por_mes,
    CATEGORIAS,
    CORES_CATEGORIAS,
)

#  Configuração 
st.set_page_config(
    page_title="Meus Gastos",
    page_icon="💰",
    layout="centered",
)

st.title(" Meus Gastos")
st.caption("Controle dos seus gastos mensais.")
st.divider()

#  Carregar dados
with st.spinner("Carregando..."):
    df = carregar_dados()

# Adicionar Gasto
with st.expander("➕ Adicionar novo gasto", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        data_gasto = st.date_input("📅 Data", value=date.today(), format="DD/MM/YYYY")
        descricao = st.text_input("📝 Descrição", placeholder="Ex: Mercado, Farmácia...")
    with col2:
        categoria = st.selectbox("🏷️ Categoria", CATEGORIAS)
        valor = st.number_input("💵 Valor (R$)", min_value=0.01, step=0.01, format="%.2f")

    if st.button("💾 Salvar gasto", type="primary", use_container_width=True):
        if not descricao.strip():
            st.warning("⚠️ Preencha a descrição.")
        else:
            with st.spinner("Salvando..."):
                adicionar_gasto(descricao.strip(), categoria, valor, data_gasto)
            st.success(f"✅ Gasto de R$ {valor:.2f} adicionado!")
            st.rerun()

st.divider()

# Filtro de Mês
if not df.empty:
    df["_mes"] = pd.to_datetime(df["Data"]).dt.to_period("M")
    meses = sorted(df["_mes"].unique(), reverse=True)
    opcoes = ["Todos os meses"] + [m.strftime("%B/%Y").capitalize() for m in meses]
    meses_map = {"Todos os meses": None, **{m.strftime("%B/%Y").capitalize(): m for m in meses}}

    mes_escolhido = st.selectbox("🗓️ Ver gastos de:", opcoes)
    periodo = meses_map[mes_escolhido]

    if periodo:
        df_view = df[df["_mes"] == periodo].copy()
    else:
        df_view = df.copy()

    df_view = df_view.drop(columns=["_mes"])
    df.drop(columns=["_mes"], inplace=True)
else:
    df_view = df.copy()
    mes_escolhido = "Todos os meses"

# Resumo 
if not df_view.empty:
    total = df_view["Valor"].sum()
    qtd = len(df_view)

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Total gasto", f"R$ {total:,.2f}")
    col2.metric("📦 Lançamentos", qtd)
    col3.metric("📉 Média por gasto", f"R$ {total/qtd:,.2f}")

    st.divider()

    #  Gráficos 
    st.subheader("📊 Gastos por Categoria")
    df_cat = resumo_por_categoria(df_view)

    col_g1, col_g2 = st.columns(2)

    with col_g1:
        fig_pizza = px.pie(
            df_cat,
            names="Categoria",
            values="Valor",
            hole=0.5,
            color="Categoria",
            color_discrete_map=CORES_CATEGORIAS,
        )
        fig_pizza.update_traces(textinfo="label+percent")
        fig_pizza.update_layout(
            showlegend=False,
            margin=dict(l=10, r=10, t=30, b=10),
            height=300,
        )
        st.plotly_chart(fig_pizza, use_container_width=True)

    with col_g2:
        fig_barra = px.bar(
            df_cat.sort_values("Valor"),
            x="Valor",
            y="Categoria",
            orientation="h",
            color="Categoria",
            color_discrete_map=CORES_CATEGORIAS,
            text_auto=".2s",
        )
        fig_barra.update_layout(
            showlegend=False,
            margin=dict(l=10, r=10, t=30, b=10),
            height=300,
        )
        fig_barra.update_xaxes(tickprefix="R$ ")
        st.plotly_chart(fig_barra, use_container_width=True)

    df_mes = resumo_por_mes(df_view)
    if len(df_mes) > 1:
        st.subheader("📈 Evolução Mensal")
        fig_linha = px.line(
            df_mes, x="Mês", y="Valor", markers=True,
        )
        fig_linha.update_traces(line=dict(color="#FF6B6B", width=3), marker=dict(size=8))
        fig_linha.update_layout(margin=dict(l=10, r=10, t=30, b=10), height=280)
        fig_linha.update_yaxes(tickprefix="R$ ")
        st.plotly_chart(fig_linha, use_container_width=True)

    st.divider()

    # Tabela com Exclusão

    st.subheader(" Lista de Gastos")

    # Botão de download
    buffer = BytesIO()
    df_dl = df_view.copy()
    df_dl["Data"] = pd.to_datetime(df_dl["Data"]).dt.strftime("%d/%m/%Y")
    df_dl.to_excel(buffer, index=False)
    buffer.seek(0)
    nome_arquivo = f"gastos_{mes_escolhido.replace('/', '-')}.xlsx"
    st.download_button(
        label="⬇️ Baixar Excel",
        data=buffer,
        file_name=nome_arquivo,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

    # Tabela com botão excluir por linha
    st.markdown("Para **excluir** um gasto, clique no 🗑️ ao lado dele:")

    for i, row in df_view.iterrows():
        col_data, col_desc, col_cat, col_val, col_btn = st.columns([2, 3, 2, 2, 1])
        col_data.write(pd.to_datetime(row["Data"]).strftime("%d/%m/%Y"))
        col_desc.write(row["Descrição"])
        col_cat.write(row["Categoria"])
        col_val.write(f"R$ {row['Valor']:,.2f}")
        if col_btn.button("🗑️", key=f"del_{i}"):
            with st.spinner("Excluindo..."):
                excluir_gasto(i)
            st.success("Gasto excluído!")
            st.rerun()

else:
    st.info("📭 Nenhum gasto encontrado. Adicione seu primeiro gasto acima!")


if __name__ == "__main__":
    pass
