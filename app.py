
import streamlit as st
import pandas as pd
import plotly.express as px


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Renewable Energy Analytics",
    page_icon="🌍",
    layout="wide"
)


# =====================================================
# 2. DASHBOARD THEME
# =====================================================

st.markdown("""
<style>

    .stApp {
        background-color: #0B1220;
        color: #F1F5F9;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1 {
        color: #2DD4BF !important;
        font-weight: 800 !important;
    }

    h2, h3 {
        color: #38BDF8 !important;
    }

    [data-testid="stSidebar"] {
        background-color: #111C2E;
    }

    [data-testid="stMetric"] {
        background-color: #172438;
        border: 1px solid #263A50;
        padding: 20px;
        border-radius: 14px;
    }

    [data-testid="stMetricLabel"] {
        color: #A9B9CC;
    }

    [data-testid="stMetricValue"] {
        color: #2DD4BF;
        font-weight: 700;
    }

    [data-testid="stPlotlyChart"] {
        background-color: #111C2E;
        border: 1px solid #263A50;
        border-radius: 14px;
        padding: 10px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #263A50;
        border-radius: 12px;
    }

    hr {
        border-color: #263A50;
    }


    /* Make Streamlit header transparent */
    [data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Remove toolbar background */
    [data-testid="stToolbar"] {
        background: transparent !important;
    }


</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. COLOUR PALETTE
# =====================================================

COLORS = {
    "renewable": "#2DD4BF",
    "solar": "#FBBF24",
    "wind": "#38BDF8",
    "hydro": "#A78BFA",
    "fossil": "#FB923C",
    "emissions": "#F87171",
    "intensity": "#C084FC"
}


# =====================================================
# 4. CHART STYLING FUNCTION
# =====================================================

def style_chart(fig, height=450):

    fig.update_layout(
        template="plotly_dark",

        paper_bgcolor="#111C2E",
        plot_bgcolor="#111C2E",

        height=height,

        font=dict(
            family="Arial",
            color="#E2E8F0",
            size=12
        ),

        title=dict(
            font=dict(
                color="#2DD4BF",
                size=19
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1"),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),

        margin=dict(
            l=55,
            r=35,
            t=90,
            b=55
        ),

        hoverlabel=dict(
            bgcolor="#172438",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        gridcolor="#263A50",
        zerolinecolor="#263A50",
        linecolor="#40536B",
        title_font_color="#CBD5E1"
    )

    fig.update_yaxes(
        gridcolor="#263A50",
        zerolinecolor="#263A50",
        linecolor="#40536B",
        title_font_color="#CBD5E1"
    )

    return fig


# =====================================================
# 5. LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    data = pd.read_csv(
        "Feature_Engineered_Renewable_Energy.csv"
    )

    return data


df = load_data()


# =====================================================
# 6. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🌍 Dashboard Filters")

st.sidebar.markdown("---")

countries = sorted(
    df["country"].dropna().unique()
)

selected_countries = st.sidebar.multiselect(
    "Select Countries / Regions",
    countries,
    default=["World"] if "World" in countries else countries[:5]
)

min_year = int(df["year"].min())
max_year = int(df["year"].max())

selected_years = st.sidebar.slider(
    "Select Year Range",
    min_year,
    max_year,
    (min_year, max_year)
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Use the filters to explore renewable energy "
    "and carbon emission patterns."
)


# =====================================================
# 7. FILTER DATA
# =====================================================

filtered_df = df[
    (df["country"].isin(selected_countries)) &
    (df["year"].between(
        selected_years[0],
        selected_years[1]
    ))
].copy()


# =====================================================
# 8. DASHBOARD HEADER
# =====================================================

st.title(
    "🌍 Global Renewable Energy and Carbon Emissions"
)

st.markdown(
    "Interactive analysis of global energy consumption, "
    "renewable energy adoption and carbon emissions."
)


st.markdown("---")

# =====================================================
# PROJECT OVERVIEW AND METHODOLOGY
# =====================================================

with st.expander("📘 Project Overview and Methodology"):

    st.markdown("### 🌍 Project Overview")

    st.write(
        """
        This project explores global renewable energy consumption,
        energy source distribution and electricity-related carbon
        emissions from 2000 to 2025.

        The objective is to understand renewable energy adoption,
        compare different energy sources and examine their
        relationship with carbon emissions across countries
        and regions.
        """
    )

    st.markdown("### 📊 Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", "2,187")
    col2.metric("Total Features", "21")
    col3.metric("Time Period", "2000–2025")

    st.write(
        "**Data Source:** Our World in Data (OWID) energy dataset"
    )

    st.markdown("### ⚙️ Data Processing and Methodology")

    st.write(
        """
        - Data inspection and cleaning.
        - Missing-value and duplicate analysis.
        - Outlier detection using the IQR method.
        - Descriptive statistical analysis.
        - Univariate, bivariate and multivariate analysis.
        - Feature engineering to derive energy shares
          and renewable-to-fossil fuel ratios.
        """
    )

    st.markdown("### 🛠️ Technologies Used")

    st.write(
        """
        - Python
        - Pandas and NumPy
        - Plotly
        - Streamlit
        - Google Colab
        - VS Code
        """
    )

if filtered_df.empty:


    st.warning(
        "Please select at least one country or region."
    )

    st.stop()


# Warn about World being selected with other entities.
if "World" in selected_countries and len(selected_countries) > 1:

    st.warning(
        "You have selected World along with other entities. "
        "Avoid combining global totals with country or regional "
        "values when interpreting summed energy consumption, "
        "as this can cause double-counting."
    )



# =====================================================
# 9. KEY PERFORMANCE INDICATORS
# =====================================================

# Find the years available for every selected entity
entity_years = [
    set(group["year"].dropna().astype(int))
    for _, group in filtered_df.groupby("country")
]

# Find common years across all selected entities
if entity_years:
    common_years = set.intersection(*entity_years)
else:
    common_years = set()

# Select the latest common year
if common_years:

    latest_common_year = max(common_years)

    # Keep records from the same year for every entity
    kpi_data = filtered_df[
        filtered_df["year"] == latest_common_year
    ]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Entities Selected",
            kpi_data["country"].nunique()
        )

    with col2:
        st.metric(
            "Average Renewable Share",
            f"{kpi_data['renewable_share'].mean():.2f}%"
        )

    with col3:
        st.metric(
            "Average Solar Share",
            f"{kpi_data['solar_share_pct'].mean():.2f}%"
        )

    with col4:
        st.metric(
            "Average Fossil Fuel Share",
            f"{kpi_data['fossil_fuel_share_pct'].mean():.2f}%"
        )

    st.caption(
        f"KPI values calculated using the latest common year: "
        f"{latest_common_year}"
    )

else:

    st.warning(
        "No common year is available across all selected entities. "
        "Please select fewer entities or adjust the year range "
        "to calculate comparable KPIs."
    )


# =====================================================
# KEY INSIGHTS FROM GLOBAL DATA
# =====================================================

st.markdown("---")
st.subheader("📊 Key Insights from Global Data")

# Extract World records
world_data = (
    df[df["country"] == "World"]
    .sort_values("year")
)

if not world_data.empty:

    first_year = world_data.iloc[0]
    last_year = world_data.iloc[-1]

    renewable_growth = (
        (last_year["renewables_energy_twh"] /
         first_year["renewables_energy_twh"]) - 1
    ) * 100

    fossil_growth = (
        (last_year["fossil_fuels_energy_twh"] /
         first_year["fossil_fuels_energy_twh"]) - 1
    ) * 100

    emissions_growth = (
        (last_year["electricity_emissions_mtco2eq"] /
         first_year["electricity_emissions_mtco2eq"]) - 1
    ) * 100

    intensity_change = (
        (last_year["electricity_carbon_intensity_gco2eq_per_kwh"] /
         first_year["electricity_carbon_intensity_gco2eq_per_kwh"]) - 1
    ) * 100

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🌱 Renewable Energy Growth")
        st.write(
            f"Global renewable energy consumption increased "
            f"by **{renewable_growth:.1f}%** between "
            f"{int(first_year['year'])} and {int(last_year['year'])}."
        )

        st.markdown("#### 🔥 Fossil Fuel Consumption")
        st.write(
            f"Global fossil fuel consumption increased "
            f"by **{fossil_growth:.1f}%** over the same period."
        )

    with col2:
        st.markdown("#### 🌍 Carbon Emissions")
        st.write(
            f"Electricity-related carbon emissions increased "
            f"by **{emissions_growth:.1f}%**."
        )

        st.markdown("#### ⚡ Carbon Intensity")
        st.write(
            f"Electricity carbon intensity decreased "
            f"by **{abs(intensity_change):.1f}%**."
        )

    st.caption(
        "Source: Processed Our World in Data energy dataset. "
        "Comparison uses global World records."
    )


# =====================================================
# 10. RENEWABLE ENERGY TRENDS
# =====================================================

st.subheader("1. Renewable Energy Trends")

fig1 = px.line(
    filtered_df,
    x="year",
    y="renewables_energy_twh",
    color="country",
    markers=True,

    color_discrete_sequence=px.colors.qualitative.Safe,

    title="Renewable Energy Consumption Over Time",

    labels={
        "year": "Year",
        "renewables_energy_twh": "Renewable Energy (TWh)",
        "country": "Country / Region"
    }
)

fig1.update_traces(
    line=dict(width=3),
    marker=dict(size=6)
)

style_chart(fig1)

st.plotly_chart(
    fig1,
    width="stretch"
)



# =====================================================
# 11. COUNTRY-WISE COMPARISON
# =====================================================

st.subheader("2. Country-wise Renewable Energy Comparison")

comparison_year = st.selectbox(
    "Choose Year",
    sorted(filtered_df["year"].unique(), reverse=True)
)

year_data = filtered_df[
    filtered_df["year"] == comparison_year
].sort_values(
    "renewables_energy_twh",
    ascending=False
)

fig2 = px.bar(
    year_data,
    x="country",
    y="renewables_energy_twh",
    title=f"Renewable Energy Consumption in {comparison_year}",
    labels={
        "country": "Country / Region",
        "renewables_energy_twh": "Renewable Energy (TWh)"
    },
    text_auto=".2s"
)

fig2.update_traces(
    marker_color=COLORS["renewable"],
    textposition="outside",
    textfont=dict(color="#E2E8F0")
)

fig2.update_xaxes(tickangle=-35)

style_chart(fig2)

st.plotly_chart(
    fig2,
    width="stretch"
)


# =====================================================
# 12. ENERGY SOURCE DISTRIBUTION
# =====================================================

st.subheader("3. Energy Source Distribution")

source_data = (
    filtered_df
    .groupby("country")[
        [
            "solar_energy_twh",
            "wind_energy_twh",
            "hydro_energy_twh"
        ]
    ]
    .mean()
    .reset_index()
)

source_long = source_data.melt(
    id_vars="country",
    var_name="Energy Source",
    value_name="Consumption (TWh)"
)

source_long["Energy Source"] = source_long[
    "Energy Source"
].map({
    "solar_energy_twh": "Solar",
    "wind_energy_twh": "Wind",
    "hydro_energy_twh": "Hydropower"
})

fig3 = px.bar(
    source_long,

    x="country",
    y="Consumption (TWh)",

    color="Energy Source",

    barmode="stack",

    color_discrete_map={
        "Solar": COLORS["solar"],
        "Wind": COLORS["wind"],
        "Hydropower": COLORS["hydro"]
    },

    title="Average Solar, Wind and Hydropower Consumption",

    labels={
        "country": "Country / Region"
    }
)

fig3.update_layout(
    xaxis_tickangle=-35
)

style_chart(fig3)

st.plotly_chart(
    fig3,
    width="stretch"
)




# =====================================================
# 13. RENEWABLE VS FOSSIL FUELS
# =====================================================

st.subheader("4. Renewable Energy vs Fossil Fuels")

energy_long = filtered_df.melt(
    id_vars=["year", "country"],
    value_vars=[
        "renewables_energy_twh",
        "fossil_fuels_energy_twh"
    ],
    var_name="Energy Type",
    value_name="Consumption (TWh)"
)

energy_long["Energy Type"] = energy_long["Energy Type"].map({
    "renewables_energy_twh": "Renewable Energy",
    "fossil_fuels_energy_twh": "Fossil Fuels"
})

fig4 = px.line(
    energy_long,
    x="year",
    y="Consumption (TWh)",
    color="Energy Type",
    line_dash="country",
    markers=True,

    color_discrete_map={
        "Renewable Energy": COLORS["renewable"],
        "Fossil Fuels": COLORS["fossil"]
    },

    title="Renewable Energy vs Fossil Fuel Consumption",

    labels={
        "year": "Year",
        "Consumption (TWh)": "Energy Consumption (TWh)",
        "country": "Country / Region"
    }
)

# Improve line visibility
fig4.update_traces(
    line=dict(width=2.5),
    marker=dict(size=5)
)

# Apply standard dashboard styling
style_chart(fig4, height=520)

# Move legend below the chart
fig4.update_layout(
    legend=dict(
        orientation="h",
        yanchor="top",
        y=-0.25,
        xanchor="center",
        x=0.5,
        bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#CBD5E1",
            size=11
        ),
        title=dict(
            text="Energy Type / Country"
        )
    ),

    margin=dict(
        l=55,
        r=35,
        t=90,
        b=130
    )
)

st.plotly_chart(
    fig4,
    width="stretch"
)




# =====================================================
# 14. CARBON EMISSIONS ANALYSIS
# =====================================================

st.subheader("5. Carbon Emissions Analysis")

fig5 = px.line(
    filtered_df,

    x="year",
    y="electricity_emissions_mtco2eq",

    color="country",

    markers=True,

    color_discrete_sequence=[
        COLORS["emissions"]
    ],

    title="Electricity-related Carbon Emissions",

    labels={
        "year": "Year",
        "electricity_emissions_mtco2eq": "Emissions (MtCO₂eq)",
        "country": "Country / Region"
    }
)

fig5.update_traces(
    line=dict(width=3),
    marker=dict(size=6)
)

style_chart(fig5)

st.plotly_chart(
    fig5,
    width="stretch"
)


# =====================================================
# 15. ELECTRICITY CARBON INTENSITY
# =====================================================

st.subheader("6. Electricity Carbon Intensity")

fig6 = px.line(
    filtered_df,

    x="year",
    y="electricity_carbon_intensity_gco2eq_per_kwh",

    color="country",

    markers=True,

    color_discrete_sequence=[
        COLORS["intensity"]
    ],

    title="Electricity Carbon Intensity Over Time",

    labels={
        "year": "Year",
        "electricity_carbon_intensity_gco2eq_per_kwh":
            "Carbon Intensity (gCO₂eq/kWh)",
        "country": "Country / Region"
    }
)

fig6.update_traces(
    line=dict(width=3),
    marker=dict(size=6)
)

style_chart(fig6)

st.plotly_chart(
    fig6,
    width="stretch"
)


# =====================================================
# 16. DATA EXPLORER
# =====================================================

st.subheader("7. Explore Dataset")

st.caption(
    "Explore the filtered renewable energy and "
    "carbon emissions records."
)

with st.expander("View Filtered Dataset"):

    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True
    )

    st.caption(
        f"Showing {len(filtered_df):,} records "
        f"and {len(filtered_df.columns)} columns."
    )



# =====================================================
# 17. PROFESSIONAL FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
<div style="text-align:center; color:#94A3B8; padding:25px 10px; line-height:1.8;">

<h3 style="color:#2DD4BF;">
🌍 Global Renewable Energy and Carbon Emissions
</h3>

<p>Data Exploration and Visualization (DEV) AAT Mini Project</p>

<p>
<b>Dataset:</b> Our World in Data (OWID) |
<b>Period:</b> 2000–2025
</p>

<p>Developed using Python, Pandas, Plotly and Streamlit</p>

<p style="font-size:12px; margin-top:15px;">
Exploring renewable energy adoption and
electricity-related carbon emissions.
</p>

</div>
    """,
    unsafe_allow_html=True
)

