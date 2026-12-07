"""
Program Name: lab 16 plot fo ohio unemployment data
Author: Bernard Paul
Purpose: to read the ohio unemployment data from a cvs file
and then convert dates and unemployment rates, then create a 
line plot using matplotlib
Starter code: OHUR.cvs as input
Date: 12/6/26

"""

import csv
import matplotlib.pyplot as plt
from datetime import datetime

#first gcreate lists to have the dates and unemployment rates stored in
dates = []
unemployment_rates = []

#will open and read the cvs file
try: 
    with open("OHUR.cvs", "r") as file:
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
    plt.figure(figsize=(10,6))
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
    plt.savefig("ohio_unemployment.png", dpi=100, bbox_inches='tight')
    plt.show()