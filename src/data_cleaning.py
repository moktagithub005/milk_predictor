import pandas as pd


def convert_time_to_hours(time_str):
    h, m, s = map(int, time_str.split(":"))
    return h + m/60 + s/3600


def load_and_clean_data(path="data/raw/milk.csv"):
    df = pd.read_csv(path)

    # Rename columns
    df = df.rename(columns={
        "Temperature(C)": "temperature",
        "Milk_Status": "quality",
        "Remaining_Time(H:MM:SS)": "shelf_life_hours"
    })

    # Convert time to numeric hours
    df["shelf_life_hours"] = df["shelf_life_hours"].apply(convert_time_to_hours)

    # Keep only required columns for V1
    df = df[["pH", "temperature", "quality", "shelf_life_hours"]]

    return df


if __name__ == "__main__":
    df = load_and_clean_data()

    print(df.head())
    print("\nColumns:", df.columns.tolist())
    print("\nClass distribution:")
    print(df["quality"].value_counts())