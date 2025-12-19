import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- Setup ---
sns.set_theme(style="whitegrid")

# Define directories
DATA_DIR = "../data"
OUTPUT_DIR = "../plots"
INPUT_FILE = "final_data_normalized_1910_1930_separate_old_new.csv"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# 2. Load the updated final processed data
INPUT_PATH = os.path.join(DATA_DIR, INPUT_FILE)
df = pd.read_csv(INPUT_PATH)

# =========================================================
# PLOT 1: Single-Axis Plot (Fertility Rate Only)
# =========================================================
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x="year", y="fertility_rate", marker="o", label="Total Fertility Rate")
plt.ylim(0, df["fertility_rate"].max() * 1.05)
plt.title("Fertility Rate Over Time (1910–1930)", fontsize=16)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Fertility Rate", fontsize=12)
plt.xticks(df["year"].astype(int)[::2])
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.axvline(x=1918, color='k', linestyle='--', linewidth=1.5, alpha=0.7)
plt.text(1918.5, 0.1, 'Civil War (1918)', rotation=90, fontsize=10, color='k', verticalalignment='bottom')
plt.savefig(os.path.join(OUTPUT_DIR, "fertility_rate_single_axis.png"), dpi=300)
plt.close()

# =========================================================
# PLOT 2: Dual-Axis Plot (Fertility Rate & Old Word Frequency)
# =========================================================
fig, ax1 = plt.subplots(figsize=(12, 7))
color1 = 'tab:blue'
ax1.set_xlabel("Year", fontsize=12)
ax1.set_ylabel("Total Fertility Rate", color=color1, fontsize=12)
line1 = ax1.plot(df["year"], df["fertility_rate"], color=color1, marker="o", label="Total Fertility Rate")
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_ylim(0, df["fertility_rate"].max() * 1.05)

ax2 = ax1.twinx()
color2 = 'tab:red'
ax2.set_ylabel("Normalized Old Word Frequency", color=color2, fontsize=12)
line2 = ax2.plot(df["year"], df["freq_old"], color=color2, marker="s", linestyle='--', label="Old Word Frequency")
ax2.tick_params(axis='y', labelcolor=color2)
ax2.set_ylim(0, df["freq_old"].max() * 1.05)

plt.axvline(x=1918, color='k', linestyle='--', linewidth=1.5, alpha=0.7)
plt.text(1918.5, 0.1, 'Civil War (1918)', rotation=90, fontsize=10, color='k', verticalalignment='bottom')

lines = line1 + line2
labels = [l.get_label() for l in lines]
ax1.legend(
    lines,
    labels,
    loc="upper left",
    bbox_to_anchor=(1.06, 1)
)
fig.tight_layout()
plt.title("Fertility Rate and Old Word Frequency (1910–1930)", fontsize=16)
plt.xticks(df["year"].astype(int)[::2])
fig.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "fertility_vs_old_word_frequency.png"), dpi=300)
plt.close()

# =========================================================
# PLOT 3: Comparison of Old vs New Word Frequency
# =========================================================
plt.figure(figsize=(12, 7))
sns.lineplot(data=df, x="year", y="freq_old", marker="o", label="Old Word Frequency")
sns.lineplot(data=df, x="year", y="freq_new", marker="s", label="New Word Frequency")
plt.title("Comparison of Old vs New Word Frequency (1910–1930)", fontsize=16)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Normalized Frequency (per Million Tokens)", fontsize=12)
plt.xticks(df["year"].astype(int)[::2])
plt.grid(True)
plt.axvline(x=1918, color='k', linestyle='--', linewidth=1.5, alpha=0.7)
plt.text(1918.5, df[["freq_old","freq_new"]].max().max()*0.05, 'Civil War (1918)', rotation=90, fontsize=10)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "old_vs_new_word_frequency.png"), dpi=300)
plt.close()

# =========================================================
# PLOT 4: Dual-Axis Plot (Fertility Rate & New Word Frequency)
# =========================================================
fig, ax1 = plt.subplots(figsize=(12, 7))
color1 = 'tab:blue'
ax1.set_xlabel("Year", fontsize=12)
ax1.set_ylabel("Total Fertility Rate", color=color1, fontsize=12)
line1 = ax1.plot(df["year"], df["fertility_rate"], color=color1, marker="o", label="Total Fertility Rate")
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_ylim(0, df["fertility_rate"].max() * 1.05)

ax2 = ax1.twinx()
color2 = 'tab:green'
ax2.set_ylabel("Normalized New Word Frequency", color=color2, fontsize=12)
line2 = ax2.plot(df["year"], df["freq_new"], color=color2, marker="s", linestyle='--', label="New Word Frequency")
ax2.tick_params(axis='y', labelcolor=color2)
ax2.set_ylim(0, df["freq_new"].max() * 1.05)

plt.axvline(x=1918, color='k', linestyle='--', linewidth=1.5, alpha=0.7)
plt.text(1918.5, 0.1, 'Civil War (1918)', rotation=90, fontsize=10, color='k', verticalalignment='bottom')

lines = line1 + line2
labels = [l.get_label() for l in lines]
ax1.legend(
    lines,
    labels,
    loc="upper left",
    bbox_to_anchor=(1.06, 1)
)
fig.tight_layout()
plt.title("Fertility Rate and New Word Frequency (1910–1930)", fontsize=16)
plt.xticks(df["year"].astype(int)[::2])
fig.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "fertility_vs_new_word_frequency.png"), dpi=300)
plt.close()


print("All plots generated and saved successfully.")
