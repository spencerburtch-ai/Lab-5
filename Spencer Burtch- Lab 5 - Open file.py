# Spencer Burtch - Lab 5 - EQSig.py

#This module contains functions that allow Python to open and read data from websites.
import urllib.request
#his module converts JSON data into Python objects such as dictionaries and lists.
import json
#This module provides functions for calculating mathematical statistics of numeric data.
import statistics

# URL containing earthquake data
url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.geojson"

#urlopen() connects to the website.
#Downloads the data found at the URL.
#Stores the downloaded response in the variable response.
response = urllib.request.urlopen(url)
data = json.loads(response.read())
#response.read() reads all the data that was downloaded.
#json.loads() converts the JSON text into a Python dictionary.
#The resulting dictionary is stored in data.
# Create a list of earthquake significance values 

#Creates an empty list named sigList.
#This list will hold all of the earthquake significance values.
sigList = []

#Starts a loop that goes through every earthquake in the dataset.
#data["features"] contains a list of earthquake records.
#During each loop, one earthquake is stored in the variable quake.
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

# the print functions to display the calculated statistics with three decimal places of precision.
print(f"The minimum sig is {minimum:.3f}")
print(f"The maximum sig is {maximum:.3f}")
print(f"The mean sig is {meanSig:.3f}")
print(f"The median sig is {medianSig:.3f}")
print(f"The standard deviation of sig is {stdDevSig:.3f}")

#This for loop will iterate through the list of modes and print each mode with three decimal places of precision.

print("The mode(s) of sig are:", end=" ")
for mode in modes:
    print(f"{mode:.3f}", end=" ")
print()