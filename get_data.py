import io
import os
import urllib.request
import zipfile

print("Downloading real bicycle braking & sensor data...")

# Download the Cycling IMU dataset directly as a ZIP file
url = "https://github.com"
response = urllib.request.urlopen(url)

# Unzip it into a clean folder called 'real_bike_data'
with zipfile.ZipFile(io.BytesIO(response.read())) as z:
  z.extractall("real_bike_data")

print("Success! Check your 'real_bike_data' folder on the left.")
