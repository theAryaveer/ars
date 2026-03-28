import random
from datetime import datetime, timedelta
import numpy as np
import cities
import string
class FlightSchedule:
    def __init__(self, airports, durations, reservation_date):
        self.airports = airports
        self.durations = durations
        self.reservation_date = reservation_date
        self.schedule = self.generate_schedule_with_numpy()

    def generate_schedule_with_numpy(self):
        schedule = {}
        airport_list = list(self.airports.keys())
        
        for i, origin in enumerate(airport_list):
            schedule[origin] = {}
            for j, destination in enumerate(airport_list):
                if origin != destination:
                    hours_until_departure = np.random.randint(6, 13)
                    departure_time = datetime.combine(self.reservation_date, datetime.min.time()) + timedelta(hours=hours_until_departure, minutes=np.random.randint(1, 60))
                    arrival_time = departure_time + timedelta(hours=int(self.durations[i][j]), minutes=np.random.randint(1, 60))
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

class Reservation:
    def __init__(self, airports, durations):
        self.airports = airports
        self.durations = durations
        self.reservation_date = None
        self.schedule = None
        self.fname = None
        self.lname = None
        self.class1 = None
        self.origin = None
        self.destination = None
        self.departure_time = None
        self.arrival_time = None
        self.airname1=None
        self.airname2=None
        self.pnr_number = self.generate_pnr_number()
        self.gate_number = self.generate_gate_number()
        self.seat_number = self.generate_seat_number()

    def generate_pnr_number(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    
    def generate_gate_number(self):
        letter = random.choice(string.ascii_uppercase)
        number = random.randint(1, 50)
        return f"{letter}{number}"

    def generate_seat_number(self):
        row = random.randint(1, 30)
        seat = random.choice(string.ascii_uppercase[:6])  # 'A' to 'F'
        return f"{row}{seat}"
    
    def set_value(self, airp, durations, reservation_date):
        self.airports = airp
        self.durations = durations
        self.reservation_date = reservation_date
        self.schedule = FlightSchedule(self.airports, self.durations, self.reservation_date).schedule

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

    def get_personal_details(self):
        print("Please provide your personal details.")
        self.fname = input("Enter your First name: ")
        self.lname = input("Enter your Last name: ")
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
                self.class1 = class1[ch - 1]
                break

        dt = self.get_reservation_date()
        self.set_value(self.airports, self.durations, dt)

    def val(self):
        while True:
            self.origin = input("Enter your origin city: ")
            self.destination = input("Enter your destination city: ")
            if self.origin in self.airports and self.destination in self.airports and self.origin != self.destination:
                self.airname1 = cities.airports_in_india[self.origin]
                self.airname2 = cities.airports_in_india[self.destination]
                return self.origin, self.destination
            else:
                print("Please enter valid cities that are different.")

    def oneWay(self):
        # Get personal details first
        self.get_personal_details()
        
        # Prompt for reservation date and set the flight schedule
        flight_schedule = FlightSchedule(self.airports, self.durations, self.reservation_date)

        # Get flight details
        origin, destination = self.val()
        flight_details = flight_schedule.get_flight_details(origin, destination)
        if flight_details:
            self.departure_time = flight_details['departure_time']
            self.arrival_time = flight_details['arrival_time']
            self.print_boarding_pass()
        else:
            print("No flights available between the selected cities.")

    def print_boarding_pass(self):
        current_time = datetime.now()

        print("_________________________________________________________________________")
        print("\t\tIndian Airlines \t\t\tBoarding Pass \t")
        print("_________________________________________________________________________")
        print(f"\t\t\t{current_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("_________________________________________________________________________")
        print(f"\t\tName of passenger: {self.fname} {self.lname}\t\t\t\t\t\t\t\t")
        print(f"\t\tClass: {self.class1}\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t")
        print(f"Flight from {self.origin} ({self.airname1}) to {self.destination} ({self.airname2}):")
        print(f"  Departure Time: {self.departure_time}")
        print(f"  Arrival Time: {self.arrival_time}")
        print("\t\t\t\t\t \t \t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\n")

# Usage example
if __name__ == "__main__":
    reservation_system = Reservation(cities.airports_in_india, durations)
    reservation_system.oneWay()
