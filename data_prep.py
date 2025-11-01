import pandas as pd
import os

AGRI_FILE = "Table_6.2_Status_of_farm_machinery_industries_in_India.csv"
CLIMATE_FILE = "seasonalFrequency_cd_Winter-1891-2021.csv"
OUT_FILE = "merged_dataset.csv"

def safe_read_csv(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return None
    try:
        df = pd.read_csv(path, low_memory=False)
        print(f"Loaded {path}: shape={df.shape}")
        return df
    except Exception as e:
        print(f"Error reading {path}: {e}")
        return None

def normalize_cols(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    return df

def prepare_agri(df):
    df = normalize_cols(df)
    num_col = next((c for c in df.columns if c.lower().strip().startswith('number')), None)
    if num_col is None:
        num_col = next((c for c in df.columns if 'no' in c.lower() or 'count' in c.lower()), None)
    if num_col:
        df[num_col] = pd.to_numeric(df[num_col], errors='coerce')
        df.rename(columns={num_col: 'Number'}, inplace=True)
    else:
        df['Number'] = pd.NA
    name_col = next((c for c in df.columns if 'equip' in c.lower() or 'manufacturer' in c.lower()), df.columns[0])
    df.rename(columns={name_col: 'Equipment'}, inplace=True)
    out = df[['Equipment','Number']].copy()
    return out

def prepare_climate(df):
    df = normalize_cols(df)
    year_col = next((c for c in df.columns if c.lower() == 'year'), None)
    candidates = [c for c in df.columns if 'January-February' in c or 'January-February: TOTAL' in c or 'January-February_TOTAL' in c]
    if not candidates:
        candidates = [c for c in df.columns if 'TOTAL' in c or 'Total' in c or 'total' in c]
    rain_col = candidates[0] if candidates else None
    if rain_col:
        df[rain_col] = pd.to_numeric(df[rain_col], errors='coerce')
        df = df[[year_col, rain_col]] if year_col else df[[rain_col]]
        df.rename(columns={rain_col: 'Winter_Total'}, inplace=True)
    else:
        df = df[[year_col]] if year_col else df.copy()
        df['Winter_Total'] = pd.NA
    if 'Year' not in df.columns:
        yr = next((c for c in df.columns if 'year' in c.lower()), None)
        if yr:
            df.rename(columns={yr: 'Year'}, inplace=True)
        else:
            pass
    if 'Year' in df.columns:
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
    return df

def main():
    df_agri = safe_read_csv(AGRI_FILE)
    df_climate = safe_read_csv(CLIMATE_FILE)
    if df_agri is None or df_climate is None:
        print("One or both files missing. Please ensure both CSV files are in the project folder.")
        return

    ag = prepare_agri(df_agri)
    cl = prepare_climate(df_climate)

    if 'Year' in cl.columns:
        years = cl['Year'].dropna().unique()
        if len(years) == 0:
            print("No valid 'Year' values found in climate data. Saving separate cleaned files.")
            ag.to_csv("clean_agri.csv", index=False)
            cl.to_csv("clean_climate.csv", index=False)
            return
        years_df = pd.DataFrame({'Year': sorted(years)})
        ag['key'] = 1
        years_df['key'] = 1
        merged = pd.merge(ag, years_df, on='key').drop(columns=['key'])
        merged = pd.merge(merged, cl, on='Year', how='left')
    else:
        merged = pd.concat([ag.reset_index(drop=True), cl.reset_index(drop=True)], axis=1)

    merged.to_csv(OUT_FILE, index=False)
    ag.to_csv("clean_agri.csv", index=False)
    cl.to_csv("clean_climate.csv", index=False)
    print(f"Saved merged dataset to {OUT_FILE} (shape={merged.shape})")
    print("Sample:")
    print(merged.head().to_string(index=False))

if __name__ == "__main__":
    main()
