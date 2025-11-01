import pandas as pd
import numpy as np

MERGED_FILE = "merged_dataset.csv"
AGRI_SOURCE = "Table_6.2_Status_of_farm_machinery_industries_in_India.csv"
CLIMATE_SOURCE = "seasonalFrequency_cd_Winter-1891-2021.csv"

def load_merged():
    df = pd.read_csv(MERGED_FILE, low_memory=False)
    df.columns = [str(c).strip() for c in df.columns]
    return df

def compare_region_rainfall(region_col1_keyword, region_col2_keyword, last_n_years=5):
    """
    Compare two IMD region columns by keyword presence (e.g., 'BOB' or 'AS' or 'LAND' or 'TOTAL').
    Because the climate CSV uses columns like 'January: BOB', we flexibly search column names.
    """
    cl = pd.read_csv(CLIMATE_SOURCE, low_memory=False)
    cols = [c for c in cl.columns if region_col1_keyword.lower() in c.lower() or region_col2_keyword.lower() in c.lower()]
    col1 = next((c for c in cl.columns if region_col1_keyword.lower() in c.lower()), None)
    col2 = next((c for c in cl.columns if region_col2_keyword.lower() in c.lower()), None)
    if col1 is None or col2 is None:
        if 'January-February' in " ".join(cl.columns):
            cand = next((c for c in cl.columns if 'January-February' in c and 'TOTAL' in c), None)
            if cand:
                col1 = col1 or cand
                col2 = col2 or cand
    if col1 is None or col2 is None:
        return {"text":"Could not identify the requested region columns in IMD CSV. Try keywords like 'BOB', 'AS', 'LAND', or 'TOTAL'.",
                "sources":[CLIMATE_SOURCE]}

    if 'Year' not in cl.columns:
        return {"text":"Climate data does not contain 'Year' column.", "sources":[CLIMATE_SOURCE]}

    cl['Year'] = pd.to_numeric(cl['Year'], errors='coerce')
    latest = int(cl['Year'].dropna().max())
    years = list(range(latest-last_n_years+1, latest+1))
    df_sub = cl[cl['Year'].isin(years)]
    df_sub[col1] = pd.to_numeric(df_sub[col1], errors='coerce')
    df_sub[col2] = pd.to_numeric(df_sub[col2], errors='coerce')
    avg1 = df_sub[col1].mean()
    avg2 = df_sub[col2].mean()

    text = (f"Average ({last_n_years} years: {years[0]}–{years[-1]})\n"
            f"- {region_col1_keyword} (column '{col1}'): {avg1:.2f}\n"
            f"- {region_col2_keyword} (column '{col2}'): {avg2:.2f}\n")
    sources = [f"{CLIMATE_SOURCE} -> columns: '{col1}', '{col2}'"]
    return {"text": text, "sources": sources, "years": years}

def top_equipments(top_n=10):
    """
    List top equipment types by 'Number' (national counts).
    """
    df = pd.read_csv(AGRI_SOURCE, low_memory=False)
    df.columns = [c.strip() for c in df.columns]
    num_col = next((c for c in df.columns if 'number' in c.lower() or 'no'==c.lower().strip()), None)
    if num_col is None:
        if len(df.columns) > 1:
            num_col = df.columns[1]
    df[num_col] = pd.to_numeric(df[num_col], errors='coerce')
    df_sorted = df.sort_values(by=num_col, ascending=False).head(top_n)
    text_lines = [f"{i+1}. {row[df.columns[0]]}: {int(row[num_col]) if not pd.isna(row[num_col]) else 'NA'}"
                  for i, (_, row) in enumerate(df_sorted.iterrows())]
    text = "Top equipment by count:\n" + "\n".join(text_lines)
    sources = [f"{AGRI_SOURCE} -> columns: '{df.columns[0]}', '{num_col}'"]
    return {"text": text, "sources": sources}

def trend_winter_total(last_n=20):
    """
    Show the trend (Year vs Winter_Total) using the climate file's winter total column.
    """
    cl = pd.read_csv(CLIMATE_SOURCE, low_memory=False)
    cand = next((c for c in cl.columns if 'January-February' in c and 'TOTAL' in c), None)
    if cand is None:
        cand = next((c for c in cl.columns if 'TOTAL' in c or 'Total' in c), None)
    if cand is None:
        return {"text":"No obvious winter total column found in climate data.", "sources":[CLIMATE_SOURCE]}

    cl['Year'] = pd.to_numeric(cl['Year'], errors='coerce')
    cl[cand] = pd.to_numeric(cl[cand], errors='coerce')
    df2 = cl[['Year', cand]].dropna().sort_values('Year').tail(last_n)
    text = "Year vs Winter total (last {} rows):\n".format(len(df2))
    text += df2.to_string(index=False)
    sources = [f"{CLIMATE_SOURCE} -> column: '{cand}'"]
    return {"text": text, "sources": sources}

def answer_question(question: str):
    q = question.lower()
    if 'compare' in q and 'rain' in q:
        import re
        parts = re.split(r'between|and', question, flags=re.I)
        if len(parts) >= 3:
            r1 = parts[1].strip()
            r2 = parts[2].strip()
            return compare_region_rainfall(r1, r2)
        return compare_region_rainfall('BOB','AS')
    if 'top' in q and ('equipment' in q or 'machinery' in q):
        return top_equipments(10)
    if 'trend' in q or 'trend' in question:
        return trend_winter_total(20)
    return {"text":"Could not parse question. Try: 'Compare rainfall between BOB and AS', 'Top equipment', 'Trend of winter total'.",
            "sources":[AGRI_SOURCE, CLIMATE_SOURCE]}
