import glob
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


# 1. Load real sensor recordings from your folders
def load_sensor_data(folder_path, label_number):
  all_files = glob.glob(os.path.join(folder_path, "**", "*.csv"), recursive=True)
  data_frames = []
  for file in all_files[:15]:  # Load first 15 recordings to keep it fast
    try:
      df = pd.read_csv(file)
      # Keep only numeric sensor columns (accelerometer & gyroscope)
      numeric_df = df.select_dtypes(include=["number"]).dropna()
      if len(numeric_df) > 10:
        numeric_df["label"] = label_number
        data_frames.append(numeric_df)
    except Exception:
      pass
  return pd.concat(data_frames, ignore_index=True) if data_frames else None


print("Loading real bicycle sensor data...")
braking_df = load_sensor_data("real_bike_data/braking_logs", 1)  # 1 = Braking
gravel_df = load_sensor_data("real_bike_data/gravel_logs", 0)  # 0 = Gravel/Bumps

if braking_df is None or gravel_df is None:
  print(
      "Could not find CSV files. Let's check what file extension is inside"
      " real_bike_data!"
  )
else:
  # Combine both real datasets
  full_data = pd.concat([braking_df, gravel_df], ignore_index=True)
  print(
      f"Loaded {len(full_data)} real sensor readings! Columns:"
      f" {list(full_data.columns[:-1])}"
  )

  # 2. Split data into Training (80%) and Testing (20%)
  X = full_data.drop(columns=["label"])
  y = full_data["label"]
  X_train, X_test, y_train, y_test = train_test_split(
      X, y, test_size=0.2, random_state=42
  )

  # 3. Train a fast AI model (Random Forest)
  print("Training AI to detect Braking vs. Bumpy Gravel...")
  ai_model = RandomForestClassifier(n_estimators=50, random_state=42)
  ai_model.fit(X_train, y_train)

  # 4. Test how smart the AI got!
  predictions = ai_model.predict(X_test)
  accuracy = accuracy_score(y_test, predictions) * 100
  print(f"SUCCESS! Your AI detects real braking with {accuracy:.1f}% accuracy!")
