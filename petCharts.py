import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 設定支援中文字體（以 Mac 為例）
matplotlib.rcParams['font.sans-serif'] = ['Heiti TC', 'PingFang TC', 'Arial Unicode MS']  # 嘗試使用系統中的中文字型
matplotlib.rcParams['axes.unicode_minus'] = False  # 修正負號顯示問題

#讀取清理後的資料
data = pd.read_csv("pet_sales_clean.csv")

# 各門市銷售量
store_counts = data["store"].value_counts()

plt.figure(figsize=(6,4))
store_counts.plot(kind="bar", color="skyblue")
plt.title("Number of Pets Sold per Store")
plt.xlabel("Store")
plt.ylabel("Number of Pets Sold")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# 保險型態分布
insurance_counts = data["insurance_type"].value_counts(dropna=False)

plt.figure(figsize=(6,4))
insurance_counts.plot(kind="bar", color="lightgreen")
plt.title("Insurance Type Distribution")
plt.xlabel("Insurance Type")
plt.ylabel("Count")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
