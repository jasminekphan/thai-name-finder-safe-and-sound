import re
import pandas as pd
from pythainlp.transliterate import pronunciate, transliterate

df = pd.read_csv("names_phonetic_bullying.csv")


def clean_syllables_for_pron(row):
  raw_syl = str(row.get("syllables_th", "")).strip()
  raw_name = str(row.get("name_th", "")).strip()
  base_text = raw_syl if raw_syl and raw_syl.lower() != "nan" else raw_name
  return re.sub(r"[-/|]+", " ", base_text).strip()

KEEP_AS_IS_SYLLABLES = {"มน", "พร", "พล", "กร", "จร", "ดล", "นน", "วน", "สน"}

def get_pron_th(text):
  """แปลงเป็นคำอ่านอักษรไทย โดยคงพยางค์สั้นที่สะกดตรงตัวอยู่แล้วไม่ให้เพี้ยน"""
  if not text:
    return ""
  try:
    parts = [p.strip() for p in text.split() if p.strip()]
    pron_parts = []
    for p in parts:
      if p in KEEP_AS_IS_SYLLABLES:
        pron_parts.append(p)
      else:
        pron_parts.append(pronunciate(p))
    return "-".join(pron_parts)
  except Exception:
    return text


def get_ipa_safe(text):
  if not text:
    return ""
  try:
    return transliterate(text, engine="thaig2p")
  except Exception:
    return ""


def build_phonetic_key(row):
  ipa = str(row.get("ipa_phonetic", "")).strip()
  if ipa:
    return re.sub(r"[˥˦˧˨˩̚ː.\s/]+", "", ipa.lower())
  pron = re.sub(r"[-.\s]+", "", str(row.get("pron_th", "")).lower())
  rom = re.sub(r"[^a-z]+", "", str(row.get("romanized", "")).lower())
  return f"{pron}|{rom}".strip("|")


df["_base_for_pron"] = df.apply(clean_syllables_for_pron, axis=1)
df["pron_th"] = df["_base_for_pron"].apply(get_pron_th)
df["ipa_phonetic"] = df["_base_for_pron"].apply(get_ipa_safe)
df["phonetic_key"] = df.apply(build_phonetic_key, axis=1)
df = df.drop(columns=["_base_for_pron"])

df.to_csv("phonetic_with_ipa.csv", index=False, encoding="utf-8-sig")
print("เสร็จสิ้น! บันทึกไฟล์ phonetic_with_ipa.csv เรียบร้อยแล้ว")
print(
    df[[
        "row_id",
        "name_th",
        "pron_th",
        "romanized",
        "ipa_phonetic",
        "phonetic_key",
    ]].head(10)
)
