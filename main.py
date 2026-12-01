import pandas as pd
import matplotlib.pyplot as plt

#Dataset
flights = pd.read_parquet("flights_zstd.parquet")

#Filter JetBlue Flights
jetblue_flights = flights[flights["airline_code"] == "B6"]


#1. Flight Statistics

#Total JetBlue Flights
total_flights = jetblue_flights.shape[0] # 0 in pandas is rows while 1 is columns

#Total Completed Flights
completed_flights = jetblue_flights[jetblue_flights["cancelled"] == 0].shape[0]

#Chart Data
flight_types = ["Completed", "Cancelled"]
flight_counts = [completed_flights, total_flights - completed_flights]

#Cancellation Percentage
cancellation_percentage = (total_flights - completed_flights) / total_flights * 100


#2. Flight Delays

#Departure Delay Rate
delayed_flights = jetblue_flights["dep_del15"].value_counts()[1]
departure_delay_rate = (delayed_flights / total_flights) * 100

#Average Departure Delay
average_departure_delay = jetblue_flights["dep_delay"].mean()

#Average Arrival Delay
average_arrival_delay = jetblue_flights["arr_delay"].mean()

#Chart Data
delay_types = ["Departure Delay", "Arrival Delay"]
delay_averages = [average_departure_delay, average_arrival_delay]

#On-Time Arrival Rate
valid_arrivals = jetblue_flights["arr_del15"].count()
on_time_arrivals = jetblue_flights["arr_del15"].value_counts()[0]
on_time_arrival_rate = (on_time_arrivals / valid_arrivals) * 100

#Arrival Delay Rate
delayed_arrivals = jetblue_flights["arr_del15"].value_counts()[1]
arrival_delay_rate = (delayed_arrivals / valid_arrivals) * 100

#Chart Data
delay_rates = ["Departure", "Arrival"]
delay_percentages = [departure_delay_rate, arrival_delay_rate]


#3. Flight Cancellations

#Weather Cancellation Rate
weather_cancellations = jetblue_flights["cancellation_code"].value_counts()["B"]
weather_cancellation_rate = (weather_cancellations / (total_flights - completed_flights)) * 100

#Airline Cancellation Rate
airline_cancellations = jetblue_flights["cancellation_code"].value_counts()["A"]
airline_cancellation_rate = (airline_cancellations / (total_flights - completed_flights)) * 100

#National Air System Cancellation Rate
nas_cancellations = jetblue_flights["cancellation_code"].value_counts()["C"]
nas_cancellation_rate = (nas_cancellations / (total_flights - completed_flights)) * 100

#Chart Data
cancellation_types = ["Airline", "Weather", "National Air System"]
cancellation_counts = [airline_cancellations, weather_cancellations, nas_cancellations]


#Start
print("===== JetBlue Flight Performance Analyzer =====")
print("1. View Flight Statistics")
print("2. View Flight Delays")
print("3. View Flight Cancellations")
print("4. Exit")


#Function Definitions

def flight_stats():
    print("Preparing your flight statistics...")
    print("Total JetBlue Flights:", total_flights)
    print("Completed JetBlue Flights:", completed_flights)

    #Chart 1 - Flight Statistics
    plt.title("JetBlue Flight Statistics") #
    plt.xlabel("Flight Status")
    plt.ylabel("Number of Flights")
    plt.grid(axis="y")
    plt.ylim(0, 18000)
    bars = plt.bar(flight_types, flight_counts, color="red")
    plt.bar_label(bars)
    plt.tight_layout()
    plt.show()

    #Chart 2 - Flight Completion Pie Chart
    plt.figure()
    plt.pie(flight_counts, labels=flight_types, autopct="%1.1f%%")
    plt.show()


def flight_delays():
    print("Preparing your flight delays...")
    print("JetBlue Departure Delay Rate:", round(departure_delay_rate, 2), "%")
    print("Departure Delay Avg:", round(average_departure_delay, 2), "minutes")
    print("Arrival Delay Avg:", round(average_arrival_delay, 2), "minutes")
    print("JetBlue On-Time Arrival Rate:", round(on_time_arrival_rate, 2), "%")
    print("JetBlue Arrival Delay Rate:", round(arrival_delay_rate, 2), "%")

    #Chart 1 - Average Flight Delays
    plt.title("JetBlue Average Flight Delays")
    plt.xlabel("Flight Type")
    plt.ylabel("Average Delay (Minutes)")
    bars = plt.bar(delay_types, delay_averages, color="blue")
    plt.bar_label(bars)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()

    #Chart 2 - Flight Delay Rates
    plt.figure()
    plt.title("JetBlue Flight Delay Rates")
    plt.xlabel("Flight Type")
    plt.ylabel("Delayed Flights (%)")
    bars = plt.bar(delay_rates, delay_percentages, color="orange")
    plt.bar_label(bars)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


def flight_cancellations():
    print("Preparing your flight cancellations...")
    print("JetBlue Cancellation Rate:", round(cancellation_percentage, 2), "%")
    print("Weather Cancellation Rate:", round(weather_cancellation_rate, 2), "%")
    print("Airline Cancellation Rate:", round(airline_cancellation_rate, 2), "%")
    print("National Air System Cancellation Rate:", round(nas_cancellation_rate, 2), "%")

    #Chart 1 - Flight Cancellation Reasons
    plt.title("JetBlue Cancellation Reasons")
    plt.xlabel("Cancellation Reason")
    plt.ylabel("Number of Cancellations")
    bars = plt.bar(cancellation_types, cancellation_counts, color="purple")
    plt.bar_label(bars)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


#User input
choice = int(input("Enter your choice: "))

while choice < 1 or choice > 4:
    print("Invalid choice, input either 1, 2, 3, 4. Please try again.")
    choice = int(input("Enter your choice: "))

if choice == 1:
    flight_stats()
elif choice == 2:
    flight_delays()
elif choice == 3:
    flight_cancellations()
elif choice == 4:
    print("It was nice having you with us")


#Definitions
#.shape(0) goes into the rows, to access columns switch the number to 1 .shape(1)
#.mean calculates the avg
#.value.count looks at the data set and the number in brackets [] is reading how many 1 there are. if I want I could switch it to a word, and it would count that
#def creates a function
#plt.title("") prints out the title at the top of the chart
#plt.xlabel("") names the x value
#plt.ylabel("") names the y value
#plt.grid brings guidelines for the user easier to read the chart i can either do it vertical or horizontal
#plt.ylim is how big I want the chart to be
#plt.bars_label puts the number ontop of each bar graph
#plt.tight_layout() adjust the spacing
#plt.show displays the chart