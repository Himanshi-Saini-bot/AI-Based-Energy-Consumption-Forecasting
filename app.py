import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF

# -----------------------
# PAGE CONFIG (IMPORTANT FIX)
# -----------------------
st.set_page_config(page_title="Energy AI Dashboard", layout="centered")

st.title("⚡ AI-Powered Energy Consumption Forecasting System")

# -----------------------
# LOAD DATA
# -----------------------
df = pd.read_csv("data/energy.csv")
df['datetime'] = pd.to_datetime(df['datetime'])

# -----------------------
# SIDEBAR
# -----------------------
st.sidebar.title("⚡ Controls")

# Date filter
st.sidebar.subheader("📅 Date Filter")
start_date = st.sidebar.date_input("Start Date", df['datetime'].min())
end_date = st.sidebar.date_input("End Date", df['datetime'].max())

# Energy filter
st.sidebar.subheader("⚡ Energy Filter")
min_energy = st.sidebar.slider("Min Energy", 0, 500, 0)
max_energy = st.sidebar.slider("Max Energy", 0, 500, 500)

# Chart type
st.sidebar.subheader("📊 Chart Type")
chart_type = st.sidebar.radio("Select Chart", ["Line Chart", "Bar Chart"])

# Download data
st.sidebar.subheader("📥 Download")
st.sidebar.download_button(
    "Download CSV",
    df.to_csv(index=False),
    file_name="energy_data.csv",
    mime="text/csv"
)

# Quick stats
st.sidebar.subheader("📌 Quick Stats")
st.sidebar.write("Avg:", round(df['energy_consumption'].mean(), 2))
st.sidebar.write("Max:", df['energy_consumption'].max())
st.sidebar.write("Min:", df['energy_consumption'].min())

# -----------------------
# FILTER DATA
# -----------------------
df = df[
    (df['datetime'].dt.date >= start_date) &
    (df['datetime'].dt.date <= end_date) &
    (df['energy_consumption'] >= min_energy) &
    (df['energy_consumption'] <= max_energy)
]

# -----------------------
# METRICS
# -----------------------
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg", round(df['energy_consumption'].mean(), 2))
col2.metric("Max", df['energy_consumption'].max())
col3.metric("Min", df['energy_consumption'].min())
col4.metric("Total", df['energy_consumption'].sum())

st.markdown("---")

# -----------------------
# GRAPH 1: ENERGY TREND (FIXED SIZE)
# -----------------------
st.subheader("📈 Energy Trend")

fig1, ax1 = plt.subplots(figsize=(6, 3))

if chart_type == "Line Chart":
    ax1.plot(df['datetime'], df['energy_consumption'], color="blue")
else:
    ax1.bar(df['datetime'], df['energy_consumption'], color="green")

plt.xticks(rotation=45)
st.pyplot(fig1)

st.markdown("---")

# -----------------------
# GRAPH 2: HOURLY PATTERN
# -----------------------
st.subheader("⏰ Hourly Pattern")

df['hour'] = df['datetime'].dt.hour
hourly = df.groupby('hour')['energy_consumption'].mean()

fig2, ax2 = plt.subplots(figsize=(6, 3))
ax2.bar(hourly.index, hourly.values, color="orange")
st.pyplot(fig2)

st.markdown("---")

# -----------------------
# GRAPH 3: DAILY TREND
# -----------------------
st.subheader("📅 Daily Trend")

df['day'] = df['datetime'].dt.date
daily = df.groupby('day')['energy_consumption'].mean()

fig3, ax3 = plt.subplots(figsize=(6, 3))
ax3.plot(daily.index, daily.values, color="green", marker="o")
plt.xticks(rotation=45)
st.pyplot(fig3)

st.markdown("---")

# -----------------------
# GRAPH 4: DISTRIBUTION
# -----------------------
st.subheader("📊 Distribution")

fig4, ax4 = plt.subplots(figsize=(6, 3))
ax4.hist(df['energy_consumption'], bins=10, color="purple")
st.pyplot(fig4)

st.markdown("---")

# -----------------------
# GRAPH 5: PIE CHART
# -----------------------
st.subheader("🥧 Usage Split")

low = (df['energy_consumption'] < 150).sum()
mid = ((df['energy_consumption'] >= 150) & (df['energy_consumption'] < 250)).sum()
high = (df['energy_consumption'] >= 250).sum()

fig5, ax5 = plt.subplots(figsize=(5, 3))
ax5.pie([low, mid, high], labels=["Low", "Medium", "High"], autopct='%1.1f%%')
st.pyplot(fig5)

st.markdown("---")

# -----------------------
# PDF REPORT
# -----------------------
st.subheader("📄 Report")

if st.button("Generate PDF Report"):

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Energy Report", ln=True)
    pdf.cell(200, 10, txt=f"Average: {df['energy_consumption'].mean():.2f}", ln=True)
    pdf.cell(200, 10, txt=f"Max: {df['energy_consumption'].max()}", ln=True)
    pdf.cell(200, 10, txt=f"Min: {df['energy_consumption'].min()}", ln=True)
    pdf.cell(200, 10, txt=f"Total: {df['energy_consumption'].sum()}", ln=True)

    pdf.output("energy_report.pdf")

    st.success("PDF Generated Successfully!")