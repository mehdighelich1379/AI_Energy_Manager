import pandas as pd

def preprocess_data(path="../data/concat/Electricite_and_Weather_Madrid.csv"):
    df = pd.read_csv(path)
    df['time'] = pd.to_datetime(df['time'], utc=True)
    df.set_index('time', inplace=True)
    df.drop_duplicates(inplace=True)

    # Drop useless columns
    cols_to_drop = [
        "generation fossil oil shale","generation fossil peat","generation geothermal",
        "generation marine","generation wind offshore",
        "generation hydro pumped storage aggregated",
        "forecast wind offshore eday ahead","generation fossil coal-derived gas"
    ]
    df.drop(columns=[c for c in cols_to_drop if c in df.columns], inplace=True, errors="ignore")

    # Fill NaNs
    df = df.fillna(df.mean(numeric_only=True))

    # Timezone
    if df.index.tz is None:
        df.index = df.index.tz_localize("UTC").tz_convert("Europe/Madrid")
    else:
        df.index = df.index.tz_convert("Europe/Madrid")
    df = df.sort_index()

    # Time features
    df["hour"]        = df.index.hour
    df["day_of_week"] = df.index.dayofweek
    df["month"]       = df.index.month
    df["is_weekend"]  = (df["day_of_week"] >= 5).astype(int)

    # Columns safe for features (no leakage)
    feature_cols = [
        'forecast solar day ahead',
        'forecast wind onshore day ahead',
        'total load forecast',
        'temp','humidity','wind_speed','clouds_all',
        'hour','day_of_week','month','is_weekend'
    ]



    # Lag & rolling 

    df["load_lag1"]   = df["load"].shift(1)
    df["load_lag24"]  = df["load"].shift(24)
    df["load_lag168"] = df["load"].shift(168)
    df["load_roll3"]  = df["load"].rolling(3, min_periods=1).mean()
    df["load_roll24"] = df["load"].rolling(24, min_periods=1).mean()
    df["load_roll168"]= df["load"].rolling(168, min_periods=1).mean()

    extra_cols = ["load_lag1","load_lag24","load_lag168","load_roll3","load_roll24","load_roll168"]

    return df, feature_cols, extra_cols
