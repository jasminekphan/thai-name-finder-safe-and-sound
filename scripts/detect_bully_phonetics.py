import re
import pandas as pd

INPUT_FILE = "phonetic_with_ipa.csv"
OUTPUT_FILE = "phonetic_bully_checked.csv"


EN_HIGH_RISK = {
    "shit", "fuck", "bitch", "dick", "ass", "slut", "whore",
    "retard", "idiot", "stupid", "moron", "dumb", "fat", "pig",
}
EN_CAUTION = {
    "gay", "cock", "suck", "poo", "pee", "die", "kill",
    "ugly", "loser", "nuts", "brat",
}

TH_HIGH_RISK = {
    "ควย", "หี", "เย็ด", "เหี้ย", "สัส", "ควาย", "หมา", "โง่", "บ้า", "ปัญญาอ่อน",
}
TH_CAUTION = {
    "อ้วน", "ดำ", "เตี้ย", "ผอม", "หัวล้าน", "ตืด", "ขี้", "เยี่ยว",
    "หื่น", "แรด", "ตอแหล", "กะหรี่",
}


SOUND_ALIKE_CAUTION = {
    "porn": ["พอน", "พร", "phon"],
}


def split_tokens_th(row):
    pron_th = str(row.get("pron_th", "") or "").strip()
    syl_th = str(row.get("syllables_th", "") or "").strip()
    source = pron_th if pron_th and pron_th.lower() != "nan" else syl_th
    tokens = [t.strip() for t in re.split(r"[-/\s|]+", source) if t.strip()]
    return tokens, "".join(tokens)


def split_tokens_en(row):
    rom = str(row.get("romanized", "") or "").lower().strip()
    if not rom or rom == "nan":
        return [], ""
    tokens = [t.strip() for t in re.split(r"[-/\s|]+", rom) if t.strip()]
    return tokens, re.sub(r"[^a-z]", "", rom)


def evaluate_bully_risk(row):
    th_tokens, th_joined = split_tokens_th(row)
    en_tokens, en_joined = split_tokens_en(row)

    high_hits, caution_hits = [], []

    for w in TH_HIGH_RISK:
        if w in th_tokens or (len(w) >= 2 and w in th_joined):
            high_hits.append(f"TH:{w}")
    for w in TH_CAUTION:
        if w in th_tokens or (len(w) >= 2 and w in th_joined):
            caution_hits.append(f"TH:{w}")

    for w in EN_HIGH_RISK:
        if w in en_tokens:
            high_hits.append(f"EN:{w}")
    for w in EN_CAUTION:
        if w in en_tokens:
            caution_hits.append(f"EN:{w}")

    for tag, variants in SOUND_ALIKE_CAUTION.items():
        for v in variants:
            v_clean = v.lower().strip()
            if v_clean in th_tokens or v_clean in en_tokens:
                caution_hits.append(f"SOUND~{tag}({v})")

    high_hits = list(dict.fromkeys(high_hits))
    caution_hits = list(dict.fromkeys(caution_hits))

    if high_hits:
        return pd.Series([
            "high_risk",
            "🔴 เสี่ยงสูง",
            f"พบเสียง/พยางค์ใกล้เคียงคำเสี่ยงสูง: {', '.join(high_hits)}",
        ])
    if caution_hits:
        return pd.Series([
            "caution",
            "🟡 ควรระวัง",
            f"พบเสียง/พยางค์ที่อาจถูกนำไปล้อเลียนได้: {', '.join(caution_hits)}",
        ])
    return pd.Series([
        "safe",
        "🟢 ปลอดภัย",
        "ไม่พบพยางค์หรือคำอ่านที่เข้าข่ายคำเสี่ยงในลิสต์เบื้องต้น",
    ])


def main():
    df = pd.read_csv(INPUT_FILE)
    df[["bully_risk_level", "bully_risk_label", "bully_reason"]] = df.apply(
        evaluate_bully_risk, axis=1
    )
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    print("=== สรุปผลสแกนทั้งไฟล์ ===")
    print(df["bully_risk_label"].value_counts(dropna=False))

    flagged = df[df["bully_risk_level"] != "safe"]
    print(f"\nจำนวนชื่อที่ถูกปักธง (🟡/🔴): {len(flagged)} รายการ")
    if not flagged.empty:
        cols = ["row_id", "name_th", "pron_th", "romanized", "bully_risk_label", "bully_reason"]
        print(flagged[cols].to_string(index=False))

if __name__ == "__main__":
    main()
