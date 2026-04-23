# 📊 Análise de Pipeline Comercial  
**Tiago Gomes**  
Case Monks — Operations  

---

## 🎯 Objetivo

Realizar a limpeza, padronização e análise de uma base de oportunidades comerciais com inconsistências, gerando insights acionáveis para o negócio.

---

## 📁 Estrutura do Projeto


case-monks/
│
├── graficos/ # Gráficos gerados na análise
├── opps_corrigido.xlsx # Base final limpa (nível oportunidade)
├── relatorio_erros.html # Auditoria de qualidade de dados
├── analise.html # Análise exploratória com gráficos
├── apresentacao.pdf # Apresentação executiva
│
├── script.py # Script de limpeza e transformação
├── relatorio.py # Geração do relatório de erros
├── analise.py # Geração das análises e gráficos


---

## 🧹 Etapas de Limpeza

A base original apresentava diversos problemas estruturais:

- Duplicação de oportunidades (nível produto)
- Inconsistências em *Lead Source*
- Tipos fora do escopo
- Divergência entre valores financeiros

### 🔧 Ações realizadas:

- Consolidação por `Opportunity_ID`
- Normalização de `Lead Source` em categorias
- Filtro de tipos válidos
- Recalculo do valor total por oportunidade
- Criação de base final em nível de deal

---

## 📈 Análise Realizada

Foram gerados indicadores chave para avaliação do pipeline:

- Receita mensal (Closed Won)
- Win Rate por canal
- Ticket médio por tipo de oportunidade
- Pipeline por estágio
- Top clientes por receita

---

## 💡 Principais Insights

- Top 3 clientes representam ~55–65% da receita  
  → Alta dependência de poucos deals  

- Win rate varia entre ~15% e ~45% por canal  
  → Qualidade de aquisição desigual  

- Pipeline concentrado em poucos estágios  
  → Possível gargalo operacional  

- Upsell apresenta maior ticket médio  
  → Potencial de crescimento na base atual  

---

## 🚀 Recomendações

- Padronização de dados via CRM (dropdowns)
- Validação automática de campos críticos
- Regra de consistência entre receita e produtos
- Monitoramento contínuo de qualidade de dados

---

## 🧠 Conclusão

A qualidade dos dados impacta diretamente a tomada de decisão.

Após a limpeza:
- Dados mais confiáveis  
- Indicadores mais precisos  
- Maior previsibilidade de receita  

→ Base pronta para suportar decisões estratégicas

---

## ⚙️ Como Executar

```bash
# 1. Limpeza dos dados
python script.py

# 2. Gerar relatório de erros
python relatorio.py

# 3. Gerar análise e gráficos
python analise.py
📎 Entregáveis
📊 Base limpa: opps_corrigido.xlsx
🧾 Auditoria: relatorio_erros.html
📈 Análise: analise.html
🎤 Apresentação: apresentacao.pdf
👨‍💻 Autor

Tiago Gomes
Analista de dados com foco em geração de insights orientados a negócio e tomada de decisão.


---

# 🔥 O que esse README faz por você

✔ Mostra organização  
✔ Mostra raciocínio analítico  
✔ Mostra clareza de comunicação  
✔ Parece projeto de gente experiente  