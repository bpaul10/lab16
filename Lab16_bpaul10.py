"""
Program Name: lab 16 plot fo ohio unemployment data
Author: Bernard Paul
Purpose: to read the ohio unemployment data from a cvs file
and then convert dates and unemployment rates, then create a 
line plot using matplotlib
Starter code: OHUR.cvs as input
Date: 12/6/26

"""
#created new branch for submission purposes 
import csv
import matplotlib.pyplot as plt
from datetime import datetime
import os #use to open the file 

folder = os.path.dirname(os.path.abspath(__file__)) # using the os to get the directory 
csv_file = os.path.join(folder, "OHUR.csv") #getting the file from the folder of the os 

print("Looking for CSV:", csv_file) # print check to see if it is gettingt he file
print("File exists:", os.path.exists(csv_file)) #print check to see if file exist 
#first gcreate lists to have the dates and unemployment rates stored in
dates = []
unemployment_rates = []

#will open and read the cvs file
try: 
    with open(csv_file, "r") as file: #changed to just have the function be the file path
        reader = csv.reader(file)
        for index, row in enumerate(reader):
            if index == 0:
                print("CVS headers:", row)
                continue
            try:
                #this will convert the data into the datetime object
                date = datetime.strptime(row[0], "%Y-%m-%d")

                # convert the unemployment rate to a float value
                rate = float(row[1])
                #will add the values to the lists it should go to 
                dates.append(date)
                unemployment_rates.append(rate)
            except (ValueError, IndexError) as error:
                print(f"Skipping invalid row {index}: {error}")

except FileNotFoundError:
    print("Error: file not found")

else:
    #create the time series line plot
    plt.figure(figsize=(12,6))
    plt.plot(dates, unemployment_rates, color = "blue", label="Ohio unemployment rate")

    plt.title("OHio unemployment (by month): 1976-2022")
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate")
    #making the grid and legend
    plt.grid(True)
    plt.legend()
    #make the format of the dates on teh x
    plt.gcf().autofmt_xdate()
    #make the plot a image
    plt.savefig("ohio_unemployment.png", dpi=300, bbox_inches='tight')
    plt.show()