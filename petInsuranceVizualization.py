# petInsuranceViz.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ========== Step 1. 讀取並清理資料 ==========
data = pd.read_csv("pet_sales_clean.csv")

# 填補空值與建立保險指標欄位
data["insurance_type"] = data["insurance_type"].fillna("未記錄")
data["has_insurance"] = data["insurance_type"].apply(lambda x: 1 if x in ["贈送", "加購"] else 0)

# ========== Step 2. 各門市保險附帶率 ==========
rate_by_store = data.groupby("store")["has_insurance"].mean().reset_index()
rate_by_store["has_insurance"] = rate_by_store["has_insurance"] * 100

print("=== 各門市保險附帶率 (%) ===")
print(rate_by_store)

# --- Seaborn 靜態圖 ---
sns.set(style="whitegrid", font="Heiti TC")  # mac字型，若是Windows可改 "Microsoft JhengHei"
plt.figure(figsize=(6,4))
sns.barplot(data=rate_by_store, x="store", y="has_insurance", palette="pastel")
plt.title("Insurance Attachment Rate by Store (%)")
plt.ylabel("Attachment Rate (%)")
plt.xlabel("Store")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("store_insurance_rate.png")
plt.show()

# --- Plotly 互動圖 ---
fig_store = px.bar(rate_by_store,
                   x="store", y="has_insurance", color="store",
                   text="has_insurance",
                   title="Insurance Attachment Rate by Store",
                   labels={"store":"Store", "has_insurance":"Attachment Rate (%)"},
                   color_discrete_sequence=px.colors.qualitative.Set2)
fig_store.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
fig_store.write_html("store_insurance_rate.html", auto_open=False)

# ========== Step 3. 狗 vs 貓 保險附帶率 ==========
species_rate = data.groupby("species")["has_insurance"].mean().reset_index()
species_rate["has_insurance"] = species_rate["has_insurance"] * 100
print("\n=== 狗 vs 貓 保險附帶率 (%) ===")
print(species_rate)

# Seaborn 靜態圖
plt.figure(figsize=(5,4))
sns.barplot(data=species_rate, x="species", y="has_insurance", palette="coolwarm")
plt.title("Insurance Attachment Rate by Species")
plt.ylabel("Attachment Rate (%)")
plt.xlabel("Species")
plt.tight_layout()
plt.savefig("species_insurance_rate.png")
plt.show()

# Plotly 圓餅圖
fig_species = px.pie(species_rate,
                     names="species", values="has_insurance",
                     title="Insurance Attachment Rate by Species",
                     color_discrete_sequence=px.colors.qualitative.Pastel)
fig_species.write_html("species_insurance_rate.html", auto_open=False)

# ========== Step 4. 每月保險附帶率趨勢 ==========
data["sold_date"] = pd.to_datetime(data["sold_date"], errors="coerce")
data = data.dropna(subset=["sold_date"])
data["month"] = data["sold_date"].dt.to_period("M").astype(str)

monthly_rate = data.groupby("month")["has_insurance"].mean().reset_index()
monthly_rate["has_insurance"] = monthly_rate["has_insurance"] * 100

print("\n=== 每月保險附帶率 (%) ===")
print(monthly_rate)

# Seaborn 線圖
plt.figure(figsize=(6,4))
sns.lineplot(data=monthly_rate, x="month", y="has_insurance", marker="o", color="teal")
plt.title("Monthly Trend of Insurance Attachment Rate")
plt.ylabel("Attachment Rate (%)")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("monthly_insurance_trend.png")
plt.show()

# Plotly 互動折線圖
fig_month = px.line(monthly_rate, x="month", y="has_insurance", markers=True,
                    title="Monthly Trend of Insurance Attachment Rate",
                    labels={"month": "Month", "has_insurance": "Attachment Rate (%)"},
                    color_discrete_sequence=["teal"])
fig_month.write_html("monthly_insurance_trend.html", auto_open=False)

# ========== Step 5. 結束提示 ==========
print("\n✅ 所有圖表已產出：")
print("  - store_insurance_rate.png / .html")
print("  - species_insurance_rate.png / .html")
print("  - monthly_insurance_trend.png / .html")
print("\n你可以用瀏覽器打開 .html 檔來查看互動版本 👀")