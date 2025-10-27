import pandas as pd
import os

print("目前工作路徑：", os.getcwd())

# 1. 讀取四個 CSV 並合併
files = [
    "寵物王國巨蛋.csv",
    "寵物王國復興.csv",
    "奧斯卡經國.csv",
    "奧斯卡土城.csv"
]

dfs = []
for f in files:
    df = pd.read_csv(f)
    df["來源門市檔名"] = f
    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

print("✅ 合併完成！總筆數：", len(data))
print("原始欄位：", list(data.columns))

# 2. 欄位重新命名（中文 -> 英文）
rename_map = {
    "目前所在店面": "store",
    "入店日期": "arrive_date",
    "出生日期": "birth_date",
    "晶片序號": "chip_id",
    "寵物種類": "species",
    "品種": "breed",
    "性別": "sex",
    "顏色": "color",
    "體重": "weight",           # 你這裡出現了體重，超讚，之後可拿來做健康/風險
    "狀態": "status",
    "日期": "sold_date",
    "對象": "buyer_type",
    "保險": "insurance_type",
    "備註": "note",
    "來源門市檔名": "source_file",
}

data = data.rename(columns=rename_map)

print("👉 重新命名後欄位：", list(data.columns))

# 3. 把日期欄位變成 datetime 型態（真正的日期，而不是文字）
date_cols = ["arrive_date", "birth_date", "sold_date"]
for col in date_cols:
    if col in data.columns:
        data[col] = pd.to_datetime(data[col], errors="coerce")

# 4. 看一下基本資訊（型態、是不是有 NaN 等）
print("\n=== data.info() ===")
print(data.info())

print("\n=== data.head() (前5列) ===")
print(data.head())

# 5. 做兩個簡單統計：門市記錄數 & 保險分布
print("\n=== 各門市資料量（銷售數） ===")
print(data["store"].value_counts())

print("\n=== 保險型態分布（贈送/加購/無保險） ===")
print(data["insurance_type"].value_counts(dropna=False))

# 6. 先把清理過的版本存成一個新檔案，之後分析都用這個檔
output_file = "pet_sales_clean.csv"
data.to_csv(output_file, index=False, encoding="utf-8-sig")
print(f"\n✅ 已輸出乾淨版資料到 {output_file}")
