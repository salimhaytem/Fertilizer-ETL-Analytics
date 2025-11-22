import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from etl.extract import extract
from etl.transform import transform

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Fertilizer ETL",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Titre principal
st.title("🌾 Dashboard d'Analyse des Fertilizants")
st.markdown("---")

# Chargement des données
@st.cache_data
def load_data(filepath):
    """Charge et transforme les données"""
    df = extract(filepath)
    df = transform(df)
    return df

# Sidebar pour les filtres
st.sidebar.header("🔍 Filtres et Options")

# Chargement du fichier
uploaded_file = st.sidebar.file_uploader(
    "Choisir un fichier CSV",
    type=['csv'],
    help="Téléchargez un fichier CSV ou utilisez le fichier par défaut"
)

if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("✅ Fichier chargé avec succès!")
else:
    try:
        df = load_data("data/fertilizer_etl_data_1000.csv")
        st.sidebar.info("📁 Utilisation du fichier par défaut")
    except FileNotFoundError:
        st.error("❌ Fichier par défaut non trouvé. Veuillez télécharger un fichier CSV.")
        st.stop()

# Filtres dans la sidebar
st.sidebar.markdown("### Filtres de données")

# Filtre par site
if 'site' in df.columns:
    sites = ['Tous'] + sorted(df['site'].dropna().unique().tolist())
    selected_site = st.sidebar.selectbox("Site", sites)
    if selected_site != 'Tous':
        df = df[df['site'] == selected_site]

# Filtre par fournisseur
if 'supplier' in df.columns:
    suppliers = ['Tous'] + sorted(df['supplier'].dropna().unique().tolist())
    selected_supplier = st.sidebar.selectbox("Fournisseur", suppliers)
    if selected_supplier != 'Tous':
        df = df[df['supplier'] == selected_supplier]

# Filtre par produit
if 'product' in df.columns:
    products = ['Tous'] + sorted(df['product'].dropna().unique().tolist())
    selected_product = st.sidebar.selectbox("Produit", products)
    if selected_product != 'Tous':
        df = df[df['product'] == selected_product]

# Filtre par date
if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    min_date = df['date'].min()
    max_date = df['date'].max()
    if pd.notna(min_date) and pd.notna(max_date):
        date_range = st.sidebar.date_input(
            "Période",
            value=(min_date.date(), max_date.date()),
            min_value=min_date.date(),
            max_value=max_date.date()
        )
        if len(date_range) == 2:
            df = df[(df['date'].dt.date >= date_range[0]) & (df['date'].dt.date <= date_range[1])]

st.sidebar.markdown("---")

# Options d'affichage
st.sidebar.markdown("### Options d'affichage")
show_data = st.sidebar.checkbox("Afficher les données", value=False)
show_stats = st.sidebar.checkbox("Afficher les statistiques", value=True)

# Métriques principales
st.markdown("### 📊 Métriques Clés")
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_cost = df['calculated_total_cost'].sum() if 'calculated_total_cost' in df.columns else 0
    st.metric("Coût Total", f"{total_cost:,.2f} €")

with col2:
    total_quantity = df['quantity_tons'].sum() if 'quantity_tons' in df.columns else 0
    st.metric("Quantité Totale", f"{total_quantity:,.2f} tonnes")

with col3:
    avg_cost_per_ton = df['calculated_cost_per_ton'].mean() if 'calculated_cost_per_ton' in df.columns else 0
    st.metric("Coût Moyen/Tonne", f"{avg_cost_per_ton:,.2f} €")

with col4:
    num_records = len(df)
    st.metric("Nombre d'enregistrements", f"{num_records:,}")

st.markdown("---")

# Statistiques détaillées
if show_stats:
    st.markdown("### 📈 Statistiques Détaillées")
    stats_col1, stats_col2 = st.columns(2)
    
    with stats_col1:
        st.markdown("#### Coûts par Catégorie")
        if all(col in df.columns for col in ['material_cost_per_ton', 'energy_cost_per_ton', 'labor_cost_per_ton', 'other_costs_per_ton']):
            cost_breakdown = pd.DataFrame({
                'Catégorie': ['Matériel', 'Énergie', 'Main d\'œuvre', 'Autres'],
                'Coût Total': [
                    (df['material_cost_per_ton'] * df['quantity_tons']).sum(),
                    (df['energy_cost_per_ton'] * df['quantity_tons']).sum(),
                    (df['labor_cost_per_ton'] * df['quantity_tons']).sum(),
                    (df['other_costs_per_ton'] * df['quantity_tons']).sum()
                ]
            })
            st.dataframe(cost_breakdown, use_container_width=True)
    
    with stats_col2:
        st.markdown("#### Top 5 Sites par Coût")
        if 'site' in df.columns and 'calculated_total_cost' in df.columns:
            top_sites = df.groupby('site')['calculated_total_cost'].sum().sort_values(ascending=False).head(5)
            st.dataframe(top_sites.reset_index(), use_container_width=True)

# Graphiques
st.markdown("### 📊 Visualisations")

# Graphique 1 et 2 - Côte à côte
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("#### Coût Total par Site")
    if 'site' in df.columns and 'calculated_total_cost' in df.columns:
        cost_by_site = df.groupby('site')['calculated_total_cost'].sum().sort_values(ascending=False)
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        cost_by_site.plot(kind='bar', ax=ax1, color='steelblue')
        ax1.set_xlabel("Site", fontsize=10)
        ax1.set_ylabel("Coût Total (€)", fontsize=10)
        ax1.set_title("Coût Total par Site", fontsize=12, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45)
        plt.tight_layout()
        st.pyplot(fig1)
        plt.close()

with chart_col2:
    st.markdown("#### Coût Total par Fournisseur")
    if 'supplier' in df.columns and 'calculated_total_cost' in df.columns:
        cost_by_supplier = df.groupby('supplier')['calculated_total_cost'].sum().sort_values(ascending=False)
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        cost_by_supplier.plot(kind='bar', ax=ax2, color='coral')
        ax2.set_xlabel("Fournisseur", fontsize=10)
        ax2.set_ylabel("Coût Total (€)", fontsize=10)
        ax2.set_title("Coût Total par Fournisseur", fontsize=12, fontweight='bold')
        ax2.tick_params(axis='x', rotation=45)
        plt.tight_layout()
        st.pyplot(fig2)
        plt.close()

# Graphique 3 - Évolution temporelle
st.markdown("#### Coût Total au Fil du Temps")
if 'date' in df.columns and 'calculated_total_cost' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    cost_over_time = df.groupby('date')['calculated_total_cost'].sum().sort_index()
    fig3, ax3 = plt.subplots(figsize=(14, 6))
    cost_over_time.plot(ax=ax3, marker='o', linewidth=2, markersize=4, color='green')
    ax3.set_xlabel("Date", fontsize=10)
    ax3.set_ylabel("Coût Total (€)", fontsize=10)
    ax3.set_title("Évolution des Coûts dans le Temps", fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig3)
    plt.close()

# Graphiques 4 et 5 - Côte à côte
chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.markdown("#### Répartition des Coûts par Site")
    if 'site' in df.columns and 'calculated_total_cost' in df.columns:
        cost_by_site_pie = df.groupby('site')['calculated_total_cost'].sum()
        fig4, ax4 = plt.subplots(figsize=(10, 8))
        cost_by_site_pie.plot.pie(ax=ax4, autopct='%1.1f%%', startangle=90, fontsize=9)
        ax4.set_ylabel("")
        ax4.set_title("Répartition des Coûts par Site", fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig4)
        plt.close()

with chart_col4:
    st.markdown("#### Heatmap Site vs Fournisseur")
    if all(col in df.columns for col in ['site', 'supplier', 'calculated_total_cost']):
        pivot_table = df.pivot_table(
            values='calculated_total_cost',
            index='site',
            columns='supplier',
            aggfunc='sum',
            fill_value=0
        )
        if not pivot_table.empty:
            fig5, ax5 = plt.subplots(figsize=(12, 8))
            sns.heatmap(pivot_table, annot=True, fmt='.0f', cmap='coolwarm', ax=ax5, cbar_kws={'label': 'Coût Total (€)'})
            ax5.set_title("Heatmap des Coûts par Site et Fournisseur", fontsize=12, fontweight='bold')
            ax5.set_xlabel("Fournisseur", fontsize=10)
            ax5.set_ylabel("Site", fontsize=10)
            plt.tight_layout()
            st.pyplot(fig5)
            plt.close()

# Affichage des données
if show_data:
    st.markdown("---")
    st.markdown("### 📋 Données")
    st.dataframe(df, use_container_width=True, height=400)
    
    # Option de téléchargement
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Télécharger les données filtrées (CSV)",
        data=csv,
        file_name="fertilizer_data_filtered.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.markdown("**Dashboard créé avec Streamlit** | Données: Fertilizer ETL")

