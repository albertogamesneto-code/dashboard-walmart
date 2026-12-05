import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from graficos import grafico_lojas
from graficos import grafico_feriados
from graficos import grafico_ano
from graficos import grafico_mes

st.set_page_config(
    page_title="Dashboard Walmart",
    page_icon="📊",
    layout="wide"
)

def formatar_valor(valor):
    if valor >= 1_000_000_000:
        return f"US$ {valor / 1_000_000_000:.2f} bi"
    elif valor >= 1_000_000:
        return f"US$ {valor / 1_000_000:.2f} mi"
    elif valor >= 1_000:
        return f"US$ {valor / 1_000:.2f} mil"
    else:
        return f"US$ {valor:.2f}"


#Estilização
st.markdown("""
            <style>

                /* Nome dos indicadores */
                [data-testid="stMetricLabel"] p {
                    font-size: 20px !important;
                }
                /* Nome dos indicadores */
                [data-testid="stMetricValue"] {
                    font-size: 30px !important;
                    font-weight: 700 !important;
                }
                /* cards dos indicadores*/
                [data-testid="stMetric"] {
                    background-color: #F0F8FF;
                    border: 1px solid #e5e7eb;
                    padding: 20px;
                    border-radius: 10px;
                }
                



            </style> 
            """, unsafe_allow_html=True)


def main():

    df = pd.read_csv("Walmart_Sales.csv")
    #print(df.columns)

    #print(df['Store'])

    st.title("📊 dashboard de Vendas - Walmart")

    st.write(
        "Análise visual das vendas das lojas walmart"
    )

    #indicadores

    faturamento_total = df["Weekly_Sales"].sum()
    media_vendas = df["Weekly_Sales"].mean()
    maior_venda = (df["Weekly_Sales"].max())
    quantidade_lojas = (df["Store"].nunique())

    col1, col2, col3, col4 = st.columns(4)

    #metric
    with col1:    
        st.metric(
            label="💰 Faturamento Total",
            value=formatar_valor(faturamento_total)   
        )
    with col2:
        st.metric(
            label="📈 Média de Vendas",
                value=formatar_valor(media_vendas)   
        )
    with col3:
        st.metric(
            label="🏆 Maior Venda",
            value=formatar_valor(maior_venda)
        )
    with col4:
        st.metric(
            label="🏠 Quantidade de lojas",
            value=quantidade_lojas
        )

    #separador
    st.markdown("---")

    st.subheader("Análise das Vendas")

    col_g1,col_g2 = st.columns(2)
    with col_g1:
        grafico_lojas(df)
       
        grafico_feriados(df)
    with col_g2:    
        grafico_ano(df)
        
        grafico_mes(df)

if __name__ == "__main__":
    main()