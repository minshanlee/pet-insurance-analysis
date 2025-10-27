import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 設定支援中文字體（以 Mac 為例）
matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'PingFang TC', 'Arial Unicode MS']  # 嘗試使用系統中的中文字型
matplotlib.rcParams['axes.unicode_minus'] = False  # 修正負號顯示問題

# 讀取清理後的資料
data = pd.read_csv("pet_sales_clean.csv")

# ======== Step 1: 清理保險欄位 ========
# 將 NaN 補成 "未記錄"
data["insurance_type"] = data["insurance_type"].fillna("未記錄")

# ======== Step 2: 為每筆資料加上「是否有保險」欄位 ========
data["has_insurance"] = data["insurance_type"].apply(
    lambda x: 1 if x in ["贈送", "加購"] else 0
)

# ======== Step 3: 計算各門市的保險附帶率 ========
insurance_rate = (
    data.groupby("store")["has_insurance"].mean().sort_values(ascending=False)
)

print("=== 各門市保險附帶率 ===")
print((insurance_rate * 100).round(2))

# ======== Step 4: 視覺化 ========
plt.figure(figsize=(6,4))
(insurance_rate * 100).plot(kind="bar", color="orange")
plt.title("Insurance Attachment Rate by Store (%)")
plt.xlabel("Store")
plt.ylabel("Attachment Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# ======== Step 5: 輸出表格結果（方便報告用） ========
insurance_rate_df = (insurance_rate * 100).round(2).reset_index()
insurance_rate_df.columns = ["store", "insurance_rate_percent"]
insurance_rate_df.to_csv("insurance_rate_by_store.csv", index=False, encoding="utf-8-sig")

print("\n✅ 已輸出保險附帶率報告：insurance_rate_by_store.csv")