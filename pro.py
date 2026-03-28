import random
import numpy as np
from datetime import datetime, timedelta
import cities

# Number of unique airports
num_airports = len(cities.airports_in_india)

# Generate random durations for flights (in hours)
durations = np.random.randint(1, 7, size=(num_airports, num_airports))
class Reservation:

# Generate random durations for flights (in hours)
    def __init__(self, airport, durations):
        self.airports = airport
        self.durations = durations
        self.reservation_date = None
        self.schedule = None

    def set_value(self, airp, durations, reservation_date):
        self.airports = airp
        self.durations = durations
        self.reservation_date = reservation_date
        self.schedule = self.generate_schedule_with_numpy()


    def get_reservation_date(self):
     while True:
        date_str = input("Enter the reservation date (dd/mm/yyyy): ")
        try:
            reservation_date = datetime.strptime(date_str, "%d/%m/%Y").date()
            today = datetime.now().date()
            max_date = today + timedelta(days=50)
            if reservation_date < today:
                print("The date cannot be in the past. Please enter a valid date.")
            elif reservation_date > max_date:
                print("The date must be within 50 days from today. Please enter a valid date.")
            else:
                return reservation_date
        except ValueError:
            print("Invalid date format. Please use dd/mm/yyyy.")
    def generate_schedule_with_numpy(self):
        schedule = {}
        airport_list = list(self.airports.keys())
        
        for i, origin in enumerate(airport_list):
            schedule[origin] = {}
            for j, destination in enumerate(airport_list):
                if origin != destination:
                    hours_until_departure = np.random.randint(6, 13)
                    departure_time = self.reservation_date + timedelta(hours=hours_until_departure) + timedelta(minutes=np.random.randint(1, 60))
                    arrival_time = departure_time + timedelta(hours=int(self.durations[i][j])) + timedelta(minutes=np.random.randint(1, 60))
                    schedule[origin][destination] = {
                        "departure_time": departure_time.strftime("%Y-%m-%d %H:%M:%S"),
                        "arrival_time": arrival_time.strftime("%Y-%m-%d %H:%M:%S")
                    }
        return schedule
    def get_flight_details(self, origin, destination):
        if origin in self.schedule and destination in self.schedule[origin]:
            return self.schedule[origin][destination]
        else:
            return None
    

    def get_personal_details(self):
        print("Please provide your personal details.")
        fname = input("Enter your First name: ")
        lname = input("Enter your Last name: ")
        passport = input("Enter your Passport number: ")
        email = input("Enter your Email: ")
        
        class1 = ["1. Economy Class", "2. Premium Economy Class", "3. Business Class", "4. First Class"]
        print("Please Enter Your Class:")
        for i in class1:
            print(i)
        while True:
            ch = int(input())
            if ch < 1 or ch > 4:
                print("Wrong Input. Please enter a valid class.")
            else:
                break

        dt=self.get_reservation_date()
        self.set_value(self,airports, durations, dt)

    def val(self):
        while True:
            origin = input("Enter your origin city: ")
            destination = input("Enter your destination city: ")
            if origin in self.airports and destination in self.airports and origin != destination:
                return origin, destination
            else:
                print("Please enter valid cities that are different.")

    def oneWay(self):
        # Get personal details first
        self.get_personal_details()
        
        # Prompt for reservation date
        reservation_date = self.get_reservation_date()
        
        # Create a flight schedule with the provided reservation date
        flight_schedule = FlightSchedule(self.airports, durations, reservation_date)

        # Get flight details
        origin, destination = self.val()
        flight_details = flight_schedule.get_flight_details(origin, destination)
        if flight_details:
            print(f"Flight from {origin} to {destination}:")
            print(f"  Departure Time: {flight_details['departure_time']}")
            print(f"  Arrival Time: {flight_details['arrival_time']}")
        else:
            print("No flights available between the selected cities.")

# Create a reservation system
reservation_system = Reservation(cities.airports_in_india, durations)

# Example usage of the reservation system
reservation_system.oneWay()