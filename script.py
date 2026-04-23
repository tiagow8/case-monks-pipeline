import pandas as pd
import numpy as np

# =========================
# 1. CARREGAR DADOS
# =========================
df = pd.read_excel("opps_corrupted.xlsx")

# =========================
# 2. LIMPEZA INICIAL
# =========================

# Padronizar strings
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()

# Corrigir caixa (lower para padronizar comparação)
df["Lead_Source_clean"] = df["Lead_Source"].str.lower()
df["Stage_clean"] = df["Stage"].str.lower()
df["Type_clean"] = df["Type"].str.lower()

# =========================
# 3. FILTRO DE ESCOPO (Type)
# =========================

valid_types = [
    "project - competitive",
    "project - not competitive",
    "change order/upsell"
]

df = df[df["Type_clean"].isin(valid_types)]

# =========================
# 4. NORMALIZAÇÃO DE LEAD SOURCE (CATEGORIA)
# =========================

def map_lead_source(val):
    if "inbound" in val and "current client" in val:
        return "Customer Success"
    elif "inbound" in val or "marketing" in val or "website" in val:
        return "Inbound"
    elif "referral" in val:
        return "Referral"
    elif "prospecting" in val:
        return "Outbound"
    elif "event" in val:
        return "Event"
    else:
        return "Unknown"

df["Lead_Source_Category"] = df["Lead_Source_clean"].apply(map_lead_source)

# =========================
# 5. CORRIGIR AMOUNT
# =========================

# Garantir numérico
df["Total_Product_Amount"] = pd.to_numeric(df["Total_Product_Amount"], errors="coerce")

# Agrupar por oportunidade
amount_corrigido = df.groupby("Opportunity_ID")["Total_Product_Amount"].sum().reset_index()
amount_corrigido.rename(columns={"Total_Product_Amount": "Amount_Corrigido"}, inplace=True)

# Juntar com base original
df = df.merge(amount_corrigido, on="Opportunity_ID", how="left")

# =========================
# 6. CRIAR BASE EM NÍVEL DE DEAL
# =========================

deal_df = df.groupby("Opportunity_ID").agg({
    "Account_Name": "first",
    "Opportunity_Name": "first",
    "Type": "first",
    "Stage": "first",
    "Lead_Source_Category": "first",
    "Lead_Office": "first",
    "Created_Date": "first",
    "Close_Date": "first",
    "Amount_Corrigido": "first"
}).reset_index()

# =========================
# 7. DATAS
# =========================

deal_df["Created_Date"] = pd.to_datetime(deal_df["Created_Date"], errors="coerce")
deal_df["Close_Date"] = pd.to_datetime(deal_df["Close_Date"], errors="coerce")

# Criar coluna de mês
deal_df["Close_Month"] = deal_df["Close_Date"].dt.to_period("M")

# =========================
# 8. EXPORTAR RESULTADO
# =========================

deal_df.to_excel("opps_corrigido.xlsx", index=False)

print("✅ Limpeza finalizada. Arquivo gerado: opps_corrigido.xlsx")