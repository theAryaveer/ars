import sam
import random
import numpy as np
from datetime import datetime, timedelta
import cities

def boarding_pass(reservation):
    print("_________________________________________________________________________")
    print("\t\tIndian Airlines \t\t\tBoarding Pass \t")
    print("_________________________________________________________________________")
    print(f"\t\t\t{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("_________________________________________________________________________")
    print(f"\t\tName of passenger: {reservation.fname} {reservation.lname}\t\t\t\t\t\t\t\t")
    print(f"\t\tClass: {reservation.class1}\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t")
    print(f"\t\tFlight from {reservation.origin} to {reservation.destination}: \t\t\t\t\t\t\t\t")
    print(f"\t\tDeparture Time: {reservation.departure_time}\t\t\t\t\t\t\t\t")
    print(f"\t\tArrival Time: {reservation.arrival_time}\t\t\t\t\t\t\t\t")
    print("\t\t\t\t\t \t \t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\n")
    print("_________________________________________________________________________")

# Number of unique airports
num_airports = len(cities.airports_in_india)

# Generate random durations for flights (in hours)
durations = np.random.randint(1, 7, size=(num_airports, num_airports))

# Create a reservation system
reservation_system = sam.Reservation(cities.airports_in_india, durations)

# Example usage of the reservation system
reservation_system.oneWay()

# Print the boarding pass
boarding_pass(reservation_system)
