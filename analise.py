import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================
# CONFIG
# =========================
arquivo = "opps_corrigido.xlsx"
pasta_graficos = "graficos"

if not os.path.exists(pasta_graficos):
    os.makedirs(pasta_graficos)

# =========================
# LOAD
# =========================
df = pd.read_excel(arquivo)

df.columns = df.columns.str.strip().str.replace(" ", "_")

print("Colunas:", df.columns.tolist())

# =========================
# FUNÇÃO DE GRÁFICO
# =========================
def salvar_grafico(series, titulo, nome_arquivo, ylabel=None):
    plt.figure(figsize=(14,7))

    series.plot(kind="bar")

    plt.title(titulo)

    if ylabel:
        plt.ylabel(ylabel)

    plt.xticks(rotation=45, ha='right', fontsize=9)

    plt.subplots_adjust(bottom=0.3)

    plt.tight_layout()

    plt.savefig(f"{pasta_graficos}/{nome_arquivo}", bbox_inches='tight')

    plt.close()

# =========================
# FILTROS
# =========================
df_won = df[df["Stage"] == "Closed Won"].copy()
df_open = df[df["Stage"] != "Closed Won"].copy()

# =========================
# 1. RECEITA MENSAL
# =========================
if "Close_Date" in df_won.columns:
    df_won["Mes"] = pd.to_datetime(df_won["Close_Date"]).dt.to_period("M")
    receita_mensal = df_won.groupby("Mes")["Amount_Corrigido"].sum()

    salvar_grafico(receita_mensal, "Receita Closed Won por Mês", "receita_mensal.png", "Valor")

# =========================
# 2. WIN RATE
# =========================
total = df.groupby("Lead_Source_Category")["Opportunity_ID"].count()
won = df_won.groupby("Lead_Source_Category")["Opportunity_ID"].count()

win_rate = (won / total).fillna(0)

salvar_grafico(win_rate, "Win Rate por Lead Source", "win_rate.png", "%")

# =========================
# 3. TICKET MÉDIO
# =========================

ticket_medio = df_won.groupby("Type")["Amount_Corrigido"].mean()

# nomes curtos
def nome_tipo(x):
    if "Upsell" in x:
        return "Upsell"
    elif "Not Competitive" in x:
        return "Proj Not Comp"
    else:
        return "Proj Comp"

ticket_medio.index = [nome_tipo(x) for x in ticket_medio.index]

plt.figure(figsize=(10,6))

ticket_medio.sort_values().plot(kind="barh")

plt.title("Ticket Médio por Type")

plt.tight_layout()

plt.savefig("graficos/ticket_medio.png", bbox_inches='tight')

plt.close()
# =========================
# 4. PIPELINE POR STAGE
# =========================
pipeline_stage = df_open.groupby("Stage")["Amount_Corrigido"].sum()

salvar_grafico(pipeline_stage, "Pipeline por Stage", "pipeline.png", "Valor")

# =========================
# 5. TOP CLIENTES
# =========================
top_clientes = df_won.groupby("Account_Name")["Amount_Corrigido"].sum().sort_values(ascending=False).head(10)

salvar_grafico(top_clientes, "Top 10 Clientes (Closed Won)", "top_clientes.png", "Valor")

print("✅ Tudo pronto! Verifique a pasta /graficos")