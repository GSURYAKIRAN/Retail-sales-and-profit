import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#111827,#1e293b);
}

/* Main Heading */
h1 {
    color: #60a5fa !important;
    text-align: center;
}

/* Sub Headings */
h2 {
    color: #22c55e !important;
}

h3 {
    color: #facc15 !important;
}

/* All Text */
p, div, span, label {
    color: white !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg,#2563eb,#7c3aed);
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    color: white !important;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
}

/* DataFrame */
[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}

/* Info Box */
[data-testid="stAlert"] {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = pd.read_csv(
    r"C:\Users\91739\OneDrive\Desktop\Mainproject1\Data\Retail Sales and Profit.csv"
)

df.columns = df.columns.str.strip()

# Convert numeric columns
for col in [
    'Quantity Ordered',
    'Price Each',
    'Cost price',
    'turnover',
    'margin'
]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Category rename
df["catégorie"] = df["catégorie"].replace({
    "Vêtements": "👕 Clothing",
    "Alimentation": "🍔 Food",
    "Électronique": "💻 Electronics",
    "Sports": "⚽ Sports"
})

# ---------------- HEADER ----------------
st.markdown("""
<h1 style='text-align:center;font-size:55px;color:#60a5fa'>
🚀 Retail Sales Dashboard
</h1>

<p style='text-align:center;color:white;font-size:18px'>
📊 Sales • 💰 Revenue • 📈 Margin Analytics
</p>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
menu = st.sidebar.selectbox(
    "📂 Select Analysis",
    [
        "🏠 Dashboard",
        "📦 Product Analysis",
        "📋 Category Analysis",
        "📊 Correlation Analysis"
    ]
)

# ---------------- DASHBOARD ----------------
if menu == "🏠 Dashboard":

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Revenue",
            f"₹{df['turnover'].sum():,.0f}"
        )

    with col2:
        st.metric(
            "📈 Margin",
            f"₹{df['margin'].sum():,.0f}"
        )

    with col3:
        st.metric(
            "📦 Units Sold",
            f"{df['Quantity Ordered'].sum():,.0f}"
        )

    with col4:
        st.metric(
            "🛍 Products",
            df["Product"].nunique()
        )

    st.markdown("---")

    st.subheader("📋 Dataset Preview")
    st.dataframe(df.head())

    st.markdown("---")

    # Problem Statement
    st.subheader("🎯 Problem Statement")

    st.info("""
    The retail industry generates large volumes of sales transactions every day.
    Businesses often face challenges in identifying top-performing products,
    profitable categories, and revenue-driving factors.

    This project aims to analyze retail sales data to understand:
    
    • Product performance and revenue contribution.
    
    • Category-wise sales distribution.
    
    • Profitability through margin analysis.
    
    • Relationships between quantity sold, price, turnover, and margin.
    
    • Key trends that support data-driven business decisions.
    """)

    st.markdown("---")

    # Business Insights
    st.subheader("📈 Business Insights")

    st.success("""
    ✅ High-performing products contribute significantly to overall revenue.

    ✅ Certain categories dominate sales and customer demand.

    ✅ Margin analysis helps identify the most profitable products.

    ✅ Revenue increases with higher product demand and pricing strategy.

    ✅ Category distribution provides insights into customer preferences.

    ✅ Correlation analysis helps understand relationships between sales variables.

    ✅ Data-driven decisions can improve inventory management and profitability.

    ✅ Businesses can prioritize top-selling products for marketing campaigns.
    """)

    st.markdown("---")

    # Conclusion
    st.subheader("📌 Conclusion")

    st.warning("""
    The Retail Sales Dashboard provides valuable insights into revenue,
    product performance, category contribution, and profit margins.

    By focusing on high-performing products, optimizing inventory,
    and improving category-level strategies, businesses can increase
    profitability and operational efficiency.

    This dashboard enables stakeholders to make informed decisions
    using data visualization and analytics.
    """)

    st.markdown("---")

    st.subheader("📊 Dataset Information")
    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")
    

# ---------------- PRODUCT ----------------
elif menu == "📦 Product Analysis":

    st.subheader("🏆 Top 10 Products by Revenue")

    product_sales = (
        df.groupby("Product")["turnover"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig = px.bar(
        x=product_sales.index,
        y=product_sales.values,
        color=product_sales.values,
        title="Top Products Revenue"
    )

    fig.update_layout(
        template="plotly_dark",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- CATEGORY ----------------
elif menu == "📋 Category Analysis":

    st.subheader("📋 Category Distribution")

    category = df["catégorie"].value_counts()

    fig = px.pie(
        values=category.values,
        names=category.index,
        hole=0.55
    )

    fig.update_layout(
        template="plotly_dark",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- CORRELATION ----------------
elif menu == "📊 Correlation Analysis":

    st.subheader("🔥 Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(10,6))

    sns.heatmap(
        df[
            [
                'Quantity Ordered',
                'Price Each',
                'Cost price',
                'turnover',
                'margin'
            ]
        ].corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax
    )

    st.pyplot(fig)