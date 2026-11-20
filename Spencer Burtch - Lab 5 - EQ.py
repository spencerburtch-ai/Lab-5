# Your First Name Last Name - Lab 5 - EQSig.py

import urllib.request
import json
import statistics

# URL containing earthquake data
url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.geojson"

# Read and load the JSON data
response = urllib.request.urlopen(url)
data = json.loads(response.read())

# Create a list of earthquake significance values
sigList = []

for quake in data["features"]:
    sigList.append(quake["properties"]["sig"])

# Calculate statistics
minimum = min(sigList)
maximum = max(sigList)
meanSig = statistics.mean(sigList)
medianSig = statistics.median(sigList)
stdDevSig = statistics.stdev(sigList)

# Find all modes
modes = statistics.multimode(sigList)

# Output results
print(f"The minimum sig is {minimum:.3f}")
print(f"The maximum sig is {maximum:.3f}")
print(f"The mean sig is {meanSig:.3f}")
print(f"The median sig is {medianSig:.3f}")
print(f"The standard deviation of sig is {stdDevSig:.3f}")

print("The mode(s) of sig are:", end=" ")
for mode in modes:
    print(f"{mode:.3f}", end=" ")
print()