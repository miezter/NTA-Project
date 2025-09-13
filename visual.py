import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("traffic_log.csv")


print("Available columns:", df.columns)


if 'Time' in df.columns:
    df.rename(columns={'Time': 'Timestamp'}, inplace=True)


df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
df = df.dropna(subset=['Timestamp'])  # Remove rows with invalid timestamps
df = df.sort_values(by='Timestamp')

# Set seaborn style
sns.set(style="whitegrid")

# --- Protocol Distribution ---
fig = plt.figure(figsize=(8, 5), facecolor='#111111')
ax = fig.add_subplot(111)
ax.set_facecolor('#1e1e1e')

protocol_counts = df['Protocol'].value_counts()
ax.bar(protocol_counts.index, protocol_counts.values, color=sns.color_palette("pastel"))
ax.set_title("Protocol Distribution", color='white')
ax.set_xlabel("Protocol", color='white')
ax.set_ylabel("Count", color='white')
ax.tick_params(colors='white')
for spine in ax.spines.values():
    spine.set_edgecolor('#888888')

plt.tight_layout()
plt.show()

# --- Top Source IPs ---
fig = plt.figure(figsize=(9, 5), facecolor='#111111')
ax = fig.add_subplot(111)
ax.set_facecolor('#1e1e1e')

top_sources = df['Source IP'].value_counts().head(5)
ax.barh(top_sources.index, top_sources.values, color=sns.color_palette("magma", len(top_sources)))
ax.set_title("Top 5 Source IPs", color='white')
ax.set_xlabel("Packet Count", color='white')
ax.set_ylabel("Source IP", color='white')
ax.tick_params(colors='white')
for spine in ax.spines.values():
    spine.set_edgecolor('#888888')

plt.tight_layout()
plt.show()

# --- Packet Size Over Time ---
packet_size_col = None
for col in df.columns:
    if 'size' in col.lower():
        packet_size_col = col
        break

if packet_size_col:
    fig = plt.figure(figsize=(10, 4), facecolor='#111111')
    ax = fig.add_subplot(111)
    ax.set_facecolor('#1e1e1e')

    sns.lineplot(x='Timestamp', y=packet_size_col, data=df, ax=ax, color='cyan')
    ax.set_title("Packet Size Over Time", color='white')
    ax.set_xlabel("Time", color='white')
    ax.set_ylabel("Packet Size (Bytes)", color='white')
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('#888888')
    plt.xticks(rotation=30)

    plt.tight_layout()
    plt.show()
else:
    print("❌ Could not find a column with 'Size' in the name. Skipping size plot.")
