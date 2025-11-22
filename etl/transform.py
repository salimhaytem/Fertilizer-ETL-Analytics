import pandas as pd

def transform(df):
    # Calculer le coût par tonne
    df["calculated_cost_per_ton"] = (
        df["material_cost_per_ton"] +
        df["energy_cost_per_ton"] +
        df["labor_cost_per_ton"] +
        df["other_costs_per_ton"]
    )

    # Calculer le coût total
    df["calculated_total_cost"] = df["calculated_cost_per_ton"] * df["quantity_tons"]

    return df