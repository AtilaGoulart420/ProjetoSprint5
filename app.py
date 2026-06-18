import pandas as pd
import streamlit as st
import plotly.express as px

# Lendo os dados
car_data = pd.read_csv('vehicles.csv')

# Cabeçalho do Aplicativo
st.header('Dashboard de Análise Exploratória de Dados de Veículos')
st.write('Selecione uma das opções abaixo para visualizar as distribuições e relações dos dados dos anúncios.')


# Criando caixas de seleção para os gráficos (Desafio Extra)
build_histogram = st.checkbox('Criar um histograma')
build_scatter = st.checkbox('Criar um gráfico de dispersão')

# Lógica para o Histograma
if build_histogram:
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros (Quilometragem)')
    
    # Criar o histograma (distribuição do odômetro)
    fig_hist = px.histogram(car_data, x="odometer", title="Distribuição de Quilometragem (Odometer)")
    
    # Exibir o gráfico
    st.plotly_chart(fig_hist, use_container_width=True)

# Lógica para o Gráfico de Dispersão
if build_scatter:
    st.write('Criando um gráfico de dispersão para analisar Preço vs Quilometragem')
    
    # Criar gráfico de dispersão (Preço vs Quilometragem)
    fig_scatter = px.scatter(car_data, x="odometer", y="price", title="Relação entre Preço e Quilometragem")
    
    # Exibir o gráfico
    st.plotly_chart(fig_scatter, use_container_width=True)