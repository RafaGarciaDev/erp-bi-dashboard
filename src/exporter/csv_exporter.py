"""CSV Exporter — Exporta datasets com separador ; para Power BI / Excel"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from loguru import logger


class CSVExporter:
    def __init__(self, output_dir: str = "output") -> None:
        self._dir = Path(output_dir)
        self._dir.mkdir(exist_ok=True)

    def export(self, df: pd.DataFrame, filename: str) -> Path:
        path = self._dir / filename
        df.to_csv(path, sep=";", index=False, encoding="utf-8-sig", decimal=",")
        logger.success(f"✅ Exportado: {path} ({len(df)} linhas)")
        return path

    def export_excel(self, datasets: dict[str, pd.DataFrame], filename: str = "erp_bi.xlsx") -> Path:
        """Exporta múltiplos DataFrames como abas de um único Excel."""
        path = self._dir / filename
        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            for sheet_name, df in datasets.items():
                df.to_excel(writer, sheet_name=sheet_name[:31], index=False)
        logger.success(f"✅ Excel exportado: {path} ({len(datasets)} abas)")
        return path
