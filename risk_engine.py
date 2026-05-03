import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime
import os


# 1. Configuração do Portfólio e Limites da Política
# Simulando R$ 100 Milhões alocados em ETFs de Renda Fixa Pública
carteira = {
    'B5P211.SA': 40000000, # Proxy para Tesouro IPCA+ Curto
    'IRFM11.SA': 35000000, # Proxy para Tesouro Prefixado
    'IMAB11.SA': 25000000, # Proxy para Tesouro IPCA+ Geral
}
pl_fundo = sum(carteira.values())

LIMITES_POLITICA = {
    'VaR_Maximo': 0.05, # 5% do PL
    'Stress_Maximo': 0.10 # 10% do PL
}

# 2. Extração de Dados Reais via API
print("Extraindo dados históricos da B3...")
tickers = list(carteira.keys())
# Baixa o preço de fechamento ajustado do útltimo 1 ano
dados_historicos = yf.download(tickers, period="1y")['Close']

# 3. O Motor Analítico (Transformando Preço em Risco)
# Calcula a variação percentual diária de cada ativo
retornos_diarios = dados_historicos.pct_change().dropna()

# A volatilidade é o desvio padrão desses retornos diários
volatilidade_diaria = retornos_diarios.std()

# Estruturando o DataFrame final de Middle Office
df_carteira = pd.DataFrame({
    'Financeiro_R$': pd.Series(carteira),
    'Volatilidade_Diaria': volatilidade_diaria
})

# Cálculo do VaR Paramétrico (Confiança de 95%, Z-Score de 1.645)
df_carteira['VaR_Individual_R$'] = df_carteira['Financeiro_R$'] * df_carteira['Volatilidade_Diaria'] * 1.645

# Cálculo de Stress Test (Cenário de choque: 3x a volatilidade histórica)
df_carteira['Stress_Individual_R$'] = df_carteira['Financeiro_R$'] * (df_carteira['Volatilidade_Diaria'] * 3)

var_total_rs = df_carteira['VaR_Individual_R$'].sum()
stress_total_rs = df_carteira['Stress_Individual_R$'].sum()

var_percentual = var_total_rs / pl_fundo
stress_percentual = stress_total_rs / pl_fundo

# 4. Automação de Controles Internos
print("\n=== RELATÓRIO DIÁRIO DE ENQUADRAMENTO DE RISCO ===")
print(f"PL do Fundo: R$ {pl_fundo:,.2f}")
print(f"VaR Atual: {var_percentual:.2%} | Limite: {LIMITES_POLITICA['VaR_Maximo']:.2%}")
print(f"Stress Atual: {stress_percentual:.2%} | Limite: {LIMITES_POLITICA['Stress_Maximo']:.2%}")
print("-" * 50)

if var_percentual > LIMITES_POLITICA['VaR_Maximo']:
    print("🔴 ALERTA CRÍTICO: Fundo desenquadrado no limite de VaR")
elif stress_percentual > LIMITES_POLITICA['Stress_Maximo']:
    print("🔴 ALERTA CRÍTICO: Fundo desenquadrado no Teste de Estresse")
else:
    print("🟢 Fundo operando dentro dos limites operacionais de risco")

# 5. Exportação de Dados para Business Intelligence (BI)
print("\nGerando base de dados para consumo do BI...")

# Captura a data de hoje para o nome do arquivo
data_atual = datetime.now().strftime("%Y-%m-%d")
nome_arquivo = f"risco_carteira_{data_atual}.csv"

# Prepara o DataFrame para exportação adicionando a data da extração (boa prática de Data Engineering)
df_carteira['Data_Processamento'] = data_atual

# Salva em formato CSV padrão Brasil (separador ponto e vírgula, decimal com vírgula)
df_carteira.to_csv(nome_arquivo, sep=';', decimal=',', encoding='utf-8-sig')

print(f"✅ Arquivo estruturado '{nome_arquivo}' exportado com sucesso na pasta raiz.")
print("Este arquivo pode ser importado diretamento no Power BI, Tableau ou Alteryx.")