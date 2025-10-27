import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 設定支援中文字體（以 Mac 為例）
matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'PingFang TC', 'Arial Unicode MS']  # 嘗試使用系統中的中文字型
matplotlib.rcParams['axes.unicode_minus'] = False  # 修正負號顯示問題

# 讀取乾淨資料
data = pd.read_csv("pet_sales_clean.csv")

# === Step 1. 清理保險欄位 ===
data["insurance_type"] = data["insurance_type"].fillna("未記錄")
data["has_insurance"] = data["insurance_type"].apply(lambda x: 1 if x in ["贈送", "加購"] else 0)

# === Step 2. 依寵物種類分析保險附帶率 ===
species_rate = (data.groupby("species")["has_insurance"].mean() * 100).round(2)
print("=== 各寵物種類保險附帶率 (%) ===")
print(species_rate)

plt.figure(figsize=(5,4))
species_rate.plot(kind="bar", color="skyblue")
plt.title("Insurance Attachment Rate by Species")
plt.ylabel("Attachment Rate (%)")
plt.xlabel("Species")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# === Step 3. 依品種 (breed) 分析前10名附保率 ===
breed_rate = (
    data.groupby("breed")["has_insurance"]
    .mean()
    .dropna()
    .sort_values(ascending=False) * 100
).round(2)

top10_breeds = breed_rate.head(10)
print("\n=== 保險附帶率前10名品種 ===")
print(top10_breeds)

plt.figure(figsize=(7,4))
top10_breeds.plot(kind="bar", color="lightcoral")
plt.title("Top 10 Breeds by Insurance Attachment Rate")
plt.ylabel("Attachment Rate (%)")
plt.xlabel("Breed")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# === Step 4. 依月份觀察保險附帶率趨勢 ===
# 有些 sold_date 可能是 NaT，先移除
data["sold_date"] = pd.to_datetime(data["sold_date"], errors="coerce")
data = data.dropna(subset=["sold_date"])

data["month"] = data["sold_date"].dt.to_period("M")
monthly_rate = (data.groupby("month")["has_insurance"].mean() * 100).round(2)
print("\n=== 每月保險附帶率趨勢 (%) ===")
print(monthly_rate)

plt.figure(figsize=(6,4))
monthly_rate.plot(marker="o", color="teal")
plt.title("Monthly Trend of Insurance Attachment Rate")
plt.xlabel("Month")
plt.ylabel("Attachment Rate (%)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()