import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_all_graphs(df):
    fig, axes = plt.subplots(3, 2, figsize=(15, 15))
    axes = axes.flatten()

    # Coût total par site
    cost_by_site = df.groupby("site")["calculated_total_cost"].sum()
    cost_by_site.plot(kind="bar", ax=axes[0], title="Coût total par site")
    axes[0].set_xlabel("Site")
    axes[0].set_ylabel("Coût total")

    # Coût total par fournisseur
    cost_by_supplier = df.groupby("supplier")["calculated_total_cost"].sum()
    cost_by_supplier.plot(kind="bar", ax=axes[1], title="Coût total par fournisseur")
    axes[1].set_xlabel("Fournisseur")
    axes[1].set_ylabel("Coût total")

    # Coût total au fil du temps
    df["date"] = pd.to_datetime(df["date"])
    cost_over_time = df.groupby("date")["calculated_total_cost"].sum()
    cost_over_time.plot(ax=axes[2], title="Coût total au fil du temps")
    axes[2].set_xlabel("Date")
    axes[2].set_ylabel("Coût total")

    # Répartition des coûts par site
    cost_by_site.plot.pie(ax=axes[3], title="Répartition des coûts par site", autopct="%1.1f%%")
    axes[3].set_ylabel("")

    # Heatmap des coûts par site et fournisseur
    pivot_table = df.pivot_table(
        values="calculated_total_cost", index="site", columns="supplier", aggfunc="sum"
    )
    sns.heatmap(pivot_table, annot=True, fmt=".2f", cmap="coolwarm", ax=axes[4])
    axes[4].set_title("Heatmap des coûts par site et fournisseur")

    # Supprimer le dernier subplot vide si nécessaire
    if len(axes) > 5:
        fig.delaxes(axes[5])

    plt.tight_layout()
    plt.show()
