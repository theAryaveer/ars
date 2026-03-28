import random
import time
import cities
import numpy as np
from datetime import datetime, timedelta
class reservation:
    def val(self):
        while(True):
            origin=input("Enter your origin city:")
            destination=input("Enter your destination city ")
            if origin in cities.airports_in_india and destination in cities.airports_in_india and origin != destination:
                return origin, destination, cities.airports_in_india[origin], cities.airports_in_india[destination]
            else:
                print("Please enter valid cities that are different.")

        
    def oneWay(self):
        fname=input("Enter you First name : ")
        lname=input("Enter you last name : ")
        passport=input("Enter you passport number: ")
        email=input("Enter your email: ")
        class1=["1.Economy Class","2.Premium Economy Class","3.Business Class","4.First Class"]
        print("Please Enter Your Class:")
        for i in class1:
            print(i)
        while(True):
            ch=int(input())
            if ch<1 or ch>4:
               print("Wrong Input ")
               print("Please Enter Your Class:")
            else:
                break
        origin=input("Enter your origin city:")
        destination=input("Enter your destination city ")
        origin, destination, origin_airport, destination_airport = self.val()


        
        
def main():
 if __name__ == "__main__":
    main()