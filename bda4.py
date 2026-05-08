import pandas as pd

# Step 1: Dataset URL

url = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_year/2013.csv.gz"

print("Fetching 2013 weather data...")

# Column names

cols = [
    'STATION',
    'DATE',
    'ELEMENT',
    'VALUE',
    'MFLAG',
    'QFLAG',
    'SFLAG',
    'TIME'
]

# Step 2: Read data in chunks

df_iter = pd.read_csv(
    url,
    compression='gzip',
    names=cols,
    iterator=True,
    chunksize=100000
)

# Step 3: Filter only SNOW records

snow_chunks = []

for chunk in df_iter:
    snow_chunk = chunk[chunk['ELEMENT'] == 'SNOW']
    snow_chunks.append(snow_chunk)

snow_data = pd.concat(snow_chunks)

# Step 4: Find maximum snowfall row

max_row = snow_data.loc[snow_data['VALUE'].idxmax()]

# Step 5: Extract details

station_id = max_row['STATION']

date_raw = str(max_row['DATE'])

# Convert YYYYMMDD → YYYY-MM-DD

formatted_date = f"{date_raw[:4]}-{date_raw[4:6]}-{date_raw[6:]}"

max_snow_mm = max_row['VALUE']

# Convert mm to inches

max_snow_inches = max_snow_mm * 0.0393701

# Step 6: Display output

print("\n" + "=" * 35)

print("MAXIMUM SNOWFALL FOUND (2013)")

print("=" * 35)

print(f"Station ID : {station_id}")

print(f"Date       : {formatted_date}")

print(f"Snowfall   : {max_snow_mm} mm")

print(f"Snowfall   : {max_snow_inches:.2f} inches")

print("=" * 35)