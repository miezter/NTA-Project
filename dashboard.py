import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time

# Page config
st.set_page_config(page_title="Live Network Packet Analyzer", layout="wide")

st.title("📡 Live Network Traffic Dashboard")

# Auto-refresh every 5 seconds
st.caption("Auto-refresh every 5 seconds.")
from streamlit.runtime.scriptrunner import RerunException
import streamlit as st

if st.button("🔄 Refresh Now"):
    st.rerun()




# Read the data
try:
    df = pd.read_csv("traffic_log.csv")

    # Rename if needed
    if 'Time' in df.columns:
        df.rename(columns={'Time': 'Timestamp'}, inplace=True)

    df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
    df = df.dropna(subset=['Timestamp'])
    df = df.sort_values(by='Timestamp')

    # Layout
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Protocol Distribution")
        protocol_counts = df['Protocol'].value_counts()
        fig, ax = plt.subplots(facecolor='#111111')
        ax.bar(protocol_counts.index, protocol_counts.values, color=sns.color_palette("pastel"))
        ax.set_facecolor('#1e1e1e')
        ax.set_title("Protocol Distribution", color='white')
        ax.set_xlabel("Protocol", color='white')
        ax.set_ylabel("Count", color='white')
        ax.tick_params(colors='white')
        for spine in ax.spines.values():
            spine.set_edgecolor('#888888')
        st.pyplot(fig)

    with col2:
        st.subheader("Top 5 Source IPs")
        top_sources = df['Source IP'].value_counts().head(5)
        fig2, ax2 = plt.subplots(facecolor='#111111')
        ax2.barh(top_sources.index, top_sources.values, color=sns.color_palette("magma", len(top_sources)))
        ax2.set_facecolor('#1e1e1e')
        ax2.set_title("Top Source IPs", color='white')
        ax2.set_xlabel("Packet Count", color='white')
        ax2.set_ylabel("Source IP", color='white')
        ax2.tick_params(colors='white')
        for spine in ax2.spines.values():
            spine.set_edgecolor('#888888')
        st.pyplot(fig2)

    st.subheader("📈 Packet Size Over Time")
    packet_size_col = None
    for col in df.columns:
        if 'size' in col.lower():
            packet_size_col = col
            break

    if packet_size_col:
        fig3, ax3 = plt.subplots(figsize=(10, 4), facecolor='#111111')
        ax3.set_facecolor('#1e1e1e')
        sns.lineplot(x='Timestamp', y=packet_size_col, data=df, ax=ax3, color='cyan')
        ax3.set_title("Packet Size Over Time", color='white')
        ax3.set_xlabel("Time", color='white')
        ax3.set_ylabel("Size (Bytes)", color='white')
        ax3.tick_params(colors='white')
        for spine in ax3.spines.values():
            spine.set_edgecolor('#888888')
        plt.xticks(rotation=30)
        st.pyplot(fig3)
    else:
        st.warning("No valid 'Size' column found for time plot.")

except Exception as e:
    st.error(f"Error reading traffic_log.csv: {e}")
