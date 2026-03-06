"""Fonte TOTVS — Dados SC6 (pedidos de venda) e SB2 (estoque)"""
from __future__ import annotations

import random
from datetime import date, timedelta

import pandas as pd


class TOTVSSource:
    _CUSTOMERS = [f"CLI{i:05d}" for i in range(1, 16)]
    _PRODUCTS = [f"PROD{i:05d}" for i in range(1, 26)]
    _VENDORS = [f"VND{i:04d}" for i in range(1, 8)]

    def get_faturamento_sc6(self, months: int = 6) -> pd.DataFrame:
        """TOTVS SC6 — Itens de pedido de venda faturados."""
        rows = []
        base = date.today().replace(day=1) - timedelta(days=months * 30)
        for i in range(1, 251):
            bill_date = base + timedelta(days=random.randint(0, months * 30))
            qty = round(random.uniform(1, 80), 2)
            price = round(random.uniform(30, 4000), 2)
            revenue = round(qty * price, 2)
            rows.append({
                "fonte_erp": "TOTVS",
                "documento": f"TVS-NF-{i:06d}",
                "cliente_id": random.choice(self._CUSTOMERS),
                "produto_id": random.choice(self._PRODUCTS),
                "filial": f"0{random.randint(1, 3)}",
                "quantidade": qty,
                "preco_unitario": price,
                "valor_liquido": revenue,
                "impostos": round(revenue * 0.132, 2),
                "data": bill_date,
                "mes": bill_date.strftime("%Y-%m"),
                "regiao": random.choice(["Sul", "Sudeste", "Norte", "Nordeste"]),
            })
        return pd.DataFrame(rows)

    def get_estoque_sb2(self) -> pd.DataFrame:
        """TOTVS SB2 — Saldo de estoque por filial/armazém."""
        rows = []
        for prod in self._PRODUCTS:
            for filial in ["01", "02", "03"]:
                min_est = round(random.uniform(15, 150), 2)
                atual = round(random.uniform(0, 500), 2)
                preco = round(random.uniform(8, 2500), 2)
                rows.append({
                    "fonte_erp": "TOTVS",
                    "produto_id": prod,
                    "descricao": f"Produto TOTVS {prod}",
                    "filial": filial,
                    "estoque_atual": atual,
                    "estoque_minimo": min_est,
                    "preco_medio": preco,
                    "valor_estoque": round(atual * preco, 2),
                    "unidade": random.choice(["UN", "KG", "CX"]),
                })
        return pd.DataFrame(rows)
