import pandas as pd
df = pd.read_csv("names_ready_check.csv")

unspec = df[df["gender_clean"] == "ไม่ระบุ"]
print("แถวที่เป็น 'ไม่ระบุ':")
print(unspec[["row_id", "name_th", "syllables_th", "gender_clean", "meaning"]].to_string())

missing_core = df[df["name_th"].isna() | df["meaning"].isna()]
print("\nจำนวนแถวที่ name_th หรือ meaning ว่าง:", len(missing_core))

df.to_csv("names_final.csv", index=False, encoding="utf-8-sig")
print("\nเซฟ names_final.csv เรียบร้อยแล้ว!")
