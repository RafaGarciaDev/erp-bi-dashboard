"""KPI Calculator — Computa métricas unificadas SAP + TOTVS"""
from __future__ import annotations

import pandas as pd
from loguru import logger


class KPICalculator:
    def calcular_faturamento(self, df: pd.DataFrame) -> pd.DataFrame:
        """Faturamento mensal consolidado por ERP e região."""
        kpi = (
            df.groupby(["mes", "fonte_erp", "regiao"])
            .agg(
                receita_liquida=("valor_liquido", "sum"),
                impostos=("impostos", "sum"),
                qtd_documentos=("documento", "count"),
                ticket_medio=("valor_liquido", "mean"),
            )
            .reset_index()
        )
        kpi["receita_bruta"] = kpi["receita_liquida"] + kpi["impostos"]
        kpi["ticket_medio"] = kpi["ticket_medio"].round(2)
        logger.success(f"✅ KPI Faturamento: {len(kpi)} linhas")
        return kpi

    def calcular_estoque(self, df: pd.DataFrame) -> pd.DataFrame:
        """Posição de estoque consolidada com KPIs de ruptura."""
        df = df.copy()
        df["cobertura_pct"] = (df["estoque_atual"] / df["estoque_minimo"].replace(0, 1) * 100).round(1)
        df["status"] = "OK"
        df.loc[df["estoque_atual"] == 0, "status"] = "RUPTURA"
        df.loc[(df["estoque_atual"] > 0) & (df["cobertura_pct"] < 80), "status"] = "CRÍTICO"

        summary = (
            df.groupby(["fonte_erp", "status"])
            .agg(
                qtd_itens=("produto_id" if "produto_id" in df.columns else "material_id", "count"),
                valor_total=("valor_estoque", "sum"),
            )
            .reset_index()
        )
        logger.success(f"✅ KPI Estoque: {len(df)} itens analisados")
        return df, summary

    def calcular_kpis_resumo(
        self,
        faturamento: pd.DataFrame,
        estoque_df: pd.DataFrame,
        compras_df: pd.DataFrame,
    ) -> pd.DataFrame:
        """Tabela de KPIs executivos para dashboard de nível C."""
        receita_total = faturamento["receita_liquida"].sum()
        receita_sap = faturamento[faturamento["fonte_erp"] == "SAP"]["receita_liquida"].sum()
        receita_totvs = faturamento[faturamento["fonte_erp"] == "TOTVS"]["receita_liquida"].sum()

        estoque_total = estoque_df["valor_estoque"].sum()
        rupturas = (estoque_df["estoque_atual"] == 0).sum()

        lead_medio = compras_df["lead_time_dias"].mean() if not compras_df.empty else 0

        kpis = [
            {"kpi": "Receita Total (R$)", "valor": round(receita_total, 2), "unidade": "BRL"},
            {"kpi": "Receita SAP (R$)", "valor": round(receita_sap, 2), "unidade": "BRL"},
            {"kpi": "Receita TOTVS (R$)", "valor": round(receita_totvs, 2), "unidade": "BRL"},
            {"kpi": "Participação SAP (%)", "valor": round(receita_sap / receita_total * 100 if receita_total else 0, 1), "unidade": "%"},
            {"kpi": "Valor Total Estoque (R$)", "valor": round(estoque_total, 2), "unidade": "BRL"},
            {"kpi": "Itens em Ruptura", "valor": int(rupturas), "unidade": "qtd"},
            {"kpi": "Lead Time Médio (dias)", "valor": round(lead_medio, 1), "unidade": "dias"},
        ]
        return pd.DataFrame(kpis)
