"""
Fonte SAP — Dados de SAP SD (faturamento) e MM (estoque/compras)
Modo simulado substituível por pyrfc ou OData em produção.
"""
from __future__ import annotations

import random
from datetime import date, timedelta

import pandas as pd


class SAPSource:
    """Retorna DataFrames com dados SAP SD/MM simulados."""

    _CUSTOMERS = [f"CLI{i:05d}" for i in range(1, 21)]
    _MATERIALS = [f"MAT{i:06d}" for i in range(1, 31)]
    _VENDORS = [f"FORN{i:04d}" for i in range(1, 11)]
    _PLANTS = ["1000", "2000"]

    def get_faturamento_sd(self, months: int = 6) -> pd.DataFrame:
        """SAP SD — Notas fiscais de saída (VBRK/VBRP)."""
        rows = []
        base = date.today().replace(day=1) - timedelta(days=months * 30)
        for i in range(1, 301):
            bill_date = base + timedelta(days=random.randint(0, months * 30))
            qty = round(random.uniform(1, 100), 2)
            price = round(random.uniform(50, 5000), 2)
            revenue = round(qty * price, 2)
            rows.append({
                "fonte_erp": "SAP",
                "documento": f"SAP-NF-{i:06d}",
                "cliente_id": random.choice(self._CUSTOMERS),
                "material_id": random.choice(self._MATERIALS),
                "planta": random.choice(self._PLANTS),
                "quantidade": qty,
                "preco_unitario": price,
                "valor_liquido": revenue,
                "impostos": round(revenue * 0.1425, 2),
                "data": bill_date,
                "mes": bill_date.strftime("%Y-%m"),
                "regiao": random.choice(["Sul", "Sudeste", "Norte", "Nordeste", "Centro-Oeste"]),
            })
        return pd.DataFrame(rows)

    def get_estoque_mm(self) -> pd.DataFrame:
        """SAP MM — Posição de estoque (MARD)."""
        rows = []
        for mat in self._MATERIALS:
            for plant in self._PLANTS:
                min_est = round(random.uniform(20, 200), 2)
                atual = round(random.uniform(0, 600), 2)
                preco = round(random.uniform(10, 3000), 2)
                rows.append({
                    "fonte_erp": "SAP",
                    "material_id": mat,
                    "descricao": f"Material SAP {mat}",
                    "planta": plant,
                    "estoque_atual": atual,
                    "estoque_minimo": min_est,
                    "preco_medio": preco,
                    "valor_estoque": round(atual * preco, 2),
                    "unidade": random.choice(["UN", "KG", "L", "CX"]),
                })
        return pd.DataFrame(rows)

    def get_compras_mm(self, months: int = 6) -> pd.DataFrame:
        """SAP MM — Pedidos de compra (EKKO/EKPO)."""
        rows = []
        base = date.today() - timedelta(days=months * 30)
        for i in range(1, 201):
            po_date = base + timedelta(days=random.randint(0, months * 30))
            lead = random.randint(3, 45)
            qty = round(random.uniform(5, 300), 2)
            price = round(random.uniform(10, 2000), 2)
            rows.append({
                "fonte_erp": "SAP",
                "pedido_compra": f"SAP-PC-{i:06d}",
                "fornecedor_id": random.choice(self._VENDORS),
                "material_id": random.choice(self._MATERIALS),
                "planta": random.choice(self._PLANTS),
                "quantidade": qty,
                "valor_total": round(qty * price, 2),
                "data_emissao": po_date,
                "data_entrega": po_date + timedelta(days=lead),
                "lead_time_dias": lead,
                "concluido": random.choice([True, False]),
            })
        return pd.DataFrame(rows)
