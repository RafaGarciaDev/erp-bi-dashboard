"""ERP BI Dashboard — Entrypoint Principal"""
from __future__ import annotations

import sys
from datetime import datetime

from loguru import logger

from src.sources.sap_source import SAPSource
from src.sources.totvs_source import TOTVSSource
from src.etl.kpi_calculator import KPICalculator
from src.exporter.csv_exporter import CSVExporter

import pandas as pd


def main() -> None:
    logger.remove()
    logger.add(sys.stdout, format="<green>{time:HH:mm:ss}</green> | <level>{level}</level> | {message}")

    logger.info("=" * 55)
    logger.info(f"📊 ERP BI Dashboard — {datetime.now():%Y-%m-%d %H:%M}")
    logger.info("=" * 55)

    sap = SAPSource()
    totvs = TOTVSSource()
    kpi = KPICalculator()
    exporter = CSVExporter()

    # 1. Extrai dados
    logger.info("📡 Extraindo dados SAP...")
    sap_fat = sap.get_faturamento_sd()
    sap_est = sap.get_estoque_mm()
    sap_compras = sap.get_compras_mm()

    logger.info("📡 Extraindo dados TOTVS...")
    tvs_fat = totvs.get_faturamento_sc6()
    tvs_est = totvs.get_estoque_sb2()

    # 2. Unifica
    fat_unificado = pd.concat([sap_fat, tvs_fat], ignore_index=True)

    # Padroniza colunas de estoque
    sap_est_std = sap_est.rename(columns={"material_id": "produto_id"})
    est_unificado = pd.concat([sap_est_std, tvs_est], ignore_index=True)

    # 3. Calcula KPIs
    kpi_fat = kpi.calcular_faturamento(fat_unificado)
    est_detalhado, est_summary = kpi.calcular_estoque(est_unificado)
    kpis_resumo = kpi.calcular_kpis_resumo(fat_unificado, est_unificado, sap_compras)

    # 4. Exporta CSVs
    exporter.export(fat_unificado, "faturamento_consolidado.csv")
    exporter.export(kpi_fat, "faturamento_por_mes_erp_regiao.csv")
    exporter.export(est_detalhado, "estoque_unificado.csv")
    exporter.export(est_summary, "estoque_resumo_status.csv")
    exporter.export(sap_compras, "compras_sap.csv")
    exporter.export(kpis_resumo, "kpis_executivos.csv")

    # 5. Exporta Excel único
    exporter.export_excel({
        "Faturamento": fat_unificado,
        "Fat_Mensal_ERP": kpi_fat,
        "Estoque": est_detalhado,
        "Estoque_Resumo": est_summary,
        "Compras_SAP": sap_compras,
        "KPIs_Executivos": kpis_resumo,
    })

    logger.info("=" * 55)
    logger.success("✅ Todos os datasets exportados para output/")
    logger.info("💡 Importe os CSVs no Power BI com separador ';'")


if __name__ == "__main__":
    main()
