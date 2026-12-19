# Thai Name Finder, Safe & Sound 🇹🇭

> *Coursework Capstone Project — Natural Language Processing (NLP)*  
> *Team Project (2 members)*

A **mini-RAG** Thai given-name recommendation system paired with a **non-judgmental phonetic bullying-detection filter**. Designed to move beyond traditional letter/numerology tools and ungrounded LLM outputs by combining semantic search, deterministic linguistic rules, and Thai/English homophone risk screening.

---

## 👤 My Role & Contributions

This was a 2-person team project. I led the **Data Engineering, Phonetic Bullying-Detection Pipeline, Prompt Engineering & Evaluation**, focusing on:
- **Data Cleaning & Structuring:** Cleaned and structured 300 Thai name entries into `names_final.csv` (with `row_id` primary keys) and prepared chunked datasets for retrieval (used in the RAG workflow; not included in this repo).
- **Phonetic & Syllabification Pipeline:** Built rule-based Thai syllabification, reading, and romanization workflows using `PyThaiNLP` and regular expressions (`build_phonetics.py` → `phonetic_with_ipa.csv`).
- **Linguistic Rule Tuning:** Designed the `KEEP_AS_IS_SYLLABLES` lock list to prevent erroneous syllable splitting (e.g., preventing *"มน"* from splitting into *"มะ-นะ"*, and handling compounds like *"ศิริกมลธิดา"*).
- **Bullying-Risk Detection Model:** Developed the homophone and phonetic similarity screening logic (`detect_bully_phonetics.py` → `phonetic_bully_checked.csv`, 11 columns) with **Safe / Caution / High-Risk** tags.
- **Prompt Engineering & Gold Test Set Evaluation:** Crafted grounded RAG prompts and built the 20-query gold test set (`T01`–`T20`) covering `semantic_only`, `filtered`, `edge_case`, and `unanswerable` queries, improving retrieval accuracy from **60% → 100%** And 20-query gold test set (`T01`-`T20`) included `meaning_direct`, `phonetic_caution`, `false_positive_trap`, `edge_case_query` for evaluating **mini-RAG** and **Phonetic and Bully Risk Detection Filter**, achieving a **100%** pass rate on combined pipeline tests.
- **Error Analysis & False-Positive Reduction:** Iteratively reduced false positives (e.g., fixing row 291 *"ติณณพงศ์"* from `phon` → `phong`).

*(My teammate handled the retrieval configuration and system integration.)*

---

## 🏗️ System Architecture & Pipeline

The system connects two workflows via a shared `row_id` and `name_th` keys across 300 curated Thai names:
1. **Data Preparation & Mini-RAG Retrieval:** Hybrid keyword + semantic search (embedding) with hard filters (gender, syllable count, `top_k`) returning up to 5 grounded name recommendations.
2. **Phonetic Bullying-Detection Filter:** Syllabification → Phonetic/IPA conversion → Cross-lingual homophone risk screening & tagging.

---

## 🧪 Evaluation Highlights
- **Gold Test Set for evaluating mini-RAG (`T01`–`T20`):** Evaluated across 4 query categories (`semantic_only`, `filtered`, `edge_case`, `unanswerable`).
- **Gold Test Set for evaluating mini-RAG & Phonetic and Bully Risk Detection Filter (`T01`–`T20`):** Evaluated across 4 categories (`meaning_direct`, `phonetic_caution`, `false_positive_trap`, `edge_case_query`).
- **Combined Pipeline:** Achieved **100%** pass rate on combined RAG + phonetic verification tests (including orthographic variants such as *"เฌอณิษฐา"* vs. *"เฌอนิษฐา"*).

---
## Pipeline & Evaluation

![Data_Pipeline_Name](images/Data_Pipeline_Name.jpg)

![Data_Pipeline_Phonetic_Detection](images/Data_Pipeline_Phonetic_Detection.jpg)

![mini-RAG_Evalution](images/mini-RAG_Evalution.jpg)

![Gold_Test_Set](images/Gold_Test_Set.jpg)

## 📂 Repository Structure

```text
thai-name-finder-safe-and-sound/
├── scripts/
│   ├── clean_data.py             
│   ├── build_phonetics.py         
│   └── detect_bully_phonetics.py  
├── sample_data/                  
│   └── sample_schema.csv
├── images/                        
└── README.md
```
> **Data Note:** *The full 300-name dataset was provided for academic coursework and is not redistributed in full here. Sample schema rows are provided in `sample_data/` to illustrate the data structure.*

## 🛠️ Tech Stack
- **Language & Libraries:** Python, `pandas`, `PyThaiNLP`, Regular Expressions (`re`)
- **Domain Focus:** Thai Syllabification, Thai and English Phonology, Data Cleaning & Schema Design, False-Positive / Error Analysis, Rubric-driven Evaluation
