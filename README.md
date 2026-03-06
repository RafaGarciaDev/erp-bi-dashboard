# 📊 ERP BI Dashboard — SAP & TOTVS Unified

> Pipeline que unifica dados de **SAP SD/MM** e **TOTVS SC6/SB2**, constrói um modelo dimensional e exporta datasets prontos para **Power BI**, **Superset** ou **Excel**.

[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://python.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Ready-yellow)](https://powerbi.microsoft.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📋 Visão Geral

```
SAP SD/MM ──┐
             ├── Unificação → Modelo Dimensional → KPIs
TOTVS SC6/SB2 ──┘                                    │
                                               ┌──────┴──────┐
                                          Power BI      PostgreSQL
                                          CSV/Excel      (opcional)
```

### KPIs Gerados

| KPI | Fonte |
|-----|-------|
| Faturamento por ERP | SAP VBRK + TOTVS SC6 |
| Margem de contribuição | SAP FI + TOTVS |
| Lead time médio | SAP EKKO + TOTVS SC7 |
| Estoque consolidado | SAP MARD + TOTVS SB2 |
| Giro de estoque | Calculado |
| Fill rate | SAP VBAK + TOTVS SC6 |

---

## 📦 Estrutura

```
erp-bi-dashboard/
├── src/
│   ├── sources/
│   │   ├── sap_source.py       # Dados SAP SD/MM simulados
│   │   └── totvs_source.py     # Dados TOTVS SC6/SB2 simulados
│   ├── etl/
│   │   ├── unifier.py          # Unificação em modelo dimensional
│   │   └── kpi_calculator.py   # Cálculo de KPIs
│   └── exporter/
│       ├── csv_exporter.py     # CSV com separador ; para Power BI
│       └── postgres_loader.py  # Carga em PostgreSQL
├── output/                     # CSVs gerados (gitignore)
├── docs/
│   └── power_bi_guide.md      # Guia de conexão Power BI
└── requirements.txt
```

---

## 🚀 Início Rápido

```bash
git clone https://github.com/RafaGarciaDev/erp-bi-dashboard.git
cd erp-bi-dashboard

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Gera todos os datasets
python -m src.main

# Os CSVs estarão em output/
ls output/
# faturamento_consolidado.csv
# estoque_unificado.csv
# kpis_resumo.csv
# lead_time_fornecedores.csv
```

---

## 📊 Importando no Power BI

1. Abra o Power BI Desktop
2. **Obter Dados → Texto/CSV**
3. Selecione os arquivos em `output/`
4. Configure separador como **ponto e vírgula (;)**
5. Construa os relacionamentos entre as tabelas

Ver `docs/power_bi_guide.md` para guia completo com modelo de dados sugerido.

---

## 📄 Licença

MIT License — Rafael Garcia
