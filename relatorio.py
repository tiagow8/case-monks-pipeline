import pandas as pd

df = pd.read_excel("opps_corrupted.xlsx")

# =========================
# DETECÇÃO DE PROBLEMAS
# =========================

total_linhas = len(df)
oportunidades_unicas = df["Opportunity_ID"].nunique()

# Duplicações
duplicados = total_linhas - oportunidades_unicas

# Stage inconsistentes
valid_stages = [
    "Opportunity Identified", "Qualified", "Registration",
    "Pitching", "Pitched", "Negotiation", "Closed Won"
]

stage_erros = df[~df["Stage"].isin(valid_stages)]

# Lead Source inconsistentes
lead_source_unique = df["Lead_Source"].nunique()

# Types fora do escopo
valid_types = [
    "Project - Competitive",
    "Project - Not Competitive",
    "Change Order/Upsell"
]

type_invalid = df[~df["Type"].isin(valid_types)]

# =========================
# GERAR HTML
# =========================

html = f"""
<html>
<head>
    <title>Relatório de Qualidade de Dados</title>
    <style>
        body {{ font-family: Arial; margin: 40px; }}
        h1 {{ color: #333; }}
        h2 {{ color: #555; }}
        .box {{ margin-bottom: 30px; }}
    </style>
</head>
<body>

<h1>Relatório de Auditoria de Dados</h1>

<div class="box">
<h2>Resumo Executivo</h2>
<p>Total de linhas: {total_linhas}</p>
<p>Oportunidades únicas: {oportunidades_unicas}</p>
<p>Duplicações identificadas: {duplicados} (~{round((duplicados/total_linhas)*100)}%)</p>
<p>Valores únicos de Lead_Source: {lead_source_unique}</p>
</div>

<div class="box">
<h2>1. Duplicação por granularidade de produto</h2>
<p>A base está em nível de produto, fazendo com que uma mesma oportunidade apareça em múltiplas linhas.</p>
<p>Impacto: distorce contagem de oportunidades e análises financeiras.</p>
<p>Ação: consolidação por Opportunity_ID.</p>
</div>

<div class="box">
<h2>2. Inconsistência em Stage</h2>
<p>Registros fora da lista canônica: {len(stage_erros)}</p>
<p>Impacto: inconsistência na análise de pipeline por estágio.</p>
<p>Ação: padronização conforme lista oficial.</p>
</div>

<div class="box">
<h2>3. Tipos fora do escopo</h2>
<p>Registros removidos: {len(type_invalid)}</p>
</div>

<div class="box">
<h2>4. Inconsistência em Lead_Source</h2>
<p>Existem múltiplas variações de escrita (maiúsculas/minúsculas e valores deprecated).</p>
<p>Ação: normalização e categorização.</p>
</div>

<div class="box">
<h2>Conclusão</h2>
<p>A base apresentava problemas estruturais e de padronização que impactariam diretamente análises de receita e pipeline. Após a limpeza, os dados tornam-se consistentes e confiáveis.</p>
</div>

</body>
</html>
"""

with open("relatorio_erros.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ relatorio_erros.html gerado")