
from abc import ABC, abstractmethod

class Ride(ABC):

    def __init__(self, distance_km: float):
        self.distance_km = distance_km
        self.is_completed = False

    @abstractmethod
    def calculate_fare(self):
        pass

    @abstractmethod
    def start_ride(self):
        pass

    @abstractmethod
    def complete_ride(self):
        pass

class PassengerAccount:

    def __init__(self, name):
        self.name = name
        self.__wallet_balance = 0.0

    def top_up_wallet(self, amount):

        if amount < 0:
            raise ValueError("Top-up amount cannot be negative!")

        self.__wallet_balance += amount

        print(f"Successfully added Php {amount:.2f}")
        print( f"Current balance: Php " f"{self.__wallet_balance:.2f}")

    def pay_for_ride(self, fare_amount):

        if fare_amount < 0:
            raise ValueError("Fare cannot be negative!")

        if self.__wallet_balance < fare_amount:
            raise ValueError( "Insufficient funds! Please top up." )

        self.__wallet_balance -= fare_amount

        print(f"Payment successful: Php {fare_amount:.2f}")
        print(f"Remaining balance: Php " f"{self.__wallet_balance:.2f}")

    def get_wallet_balance(self):
        return self.__wallet_balance

class DriverAccount:

    def __init__(self, name, vehicle_plate):
        self.name = name
        self.vehicle_plate = vehicle_plate

        self.__rating = 5.0
        self.__total_trips = 0

    def add_rating(self, new_rating):

        if new_rating < 1.0 or new_rating > 5.0:
            raise ValueError("Invalid rating!")

        total_score = ( self.__rating * self.__total_trips) + new_rating
        self.__total_trips += 1
        self.__rating = total_score / self.__total_trips

    def get_rating_info(self):
        return ( f"Driver {self.name} ({self.vehicle_plate}) - " f"Rating: {self.__rating:.2f} stars "f"({self.__total_trips} trips)")

class StandardRide(Ride):

    def __init__(self, distance_km):
        super().__init__(distance_km)

        self.__base_rate = 5.00

    def calculate_fare(self):
        return (self.__base_rate + (self.distance_km * 1.50))

    def start_ride(self):
        print(
            f"Starting Standard Ride for "
            f"{self.distance_km} km."
        )

    def complete_ride(self):

        self.is_completed = True

        print("\n========== STANDARD RIDE RECEIPT ==========")
        print(f"Distance: {self.distance_km} km")
        print(
            f"Total Fare: Php "
            f"{self.calculate_fare():.2f}"
        )
        print("Standard Ride completed!")

class PremiumRide(Ride):

    def __init__(self, distance_km, complimentary_snack):
        super().__init__(distance_km)

        self.__premium_base_rate = 15.00
        self.__complimentary_snack = complimentary_snack

    def calculate_fare(self):
        return (self.__premium_base_rate + (self.distance_km * 3.00))

    def start_ride(self):
        print(f"Starting Premium Ride for " f"{self.distance_km} km.")

    def complete_ride(self):
        self.is_completed = True

        print("\n========== PREMIUM VIP RECEIPT ==========")
        print(f"Distance: {self.distance_km} km")
        print(f"Total Fare: Php " f"{self.calculate_fare():.2f}")
        print(f"Complimentary Snack: " f"{self.__complimentary_snack}")
        print("Premium Ride completed!")

class RideDispatcher:
    def process_ride_queue(self, ride_list):

        print("--- Dispatching Ride Queue ---")

        total_revenue = 0.0

        for ride in ride_list:

            ride.start_ride()
            total_revenue += ride.calculate_fare()
            ride.complete_ride()

        print( f"\nTotal Revenue for this batch: " f"php{total_revenue:.2f}")

if __name__ == "__main__":

    print("========================================")
    print("           RIDESHARE SYSTEM")
    print("       PRACTICAL 1 AND PRACTICAL 2")
    print("========================================")

    print("\n========== PASSENGER ACCOUNT ==========")

    passenger = PassengerAccount("Hadassah")

    print("Passenger:", passenger.name)

    print("\n========== WALLET TOP-UP ==========")

    passenger.top_up_wallet(500)

    print("\n========== RIDE PAYMENT ==========")

    passenger.pay_for_ride(150)


    print("\n========== NEGATIVE TOP-UP TEST ==========")

    try:
        passenger.top_up_wallet(-100)

    except ValueError as error:
        print("Transaction Rejected:", error)


    print("\n========== INSUFFICIENT FUNDS TEST ==========")

    try:
        passenger.pay_for_ride(1000)

    except ValueError as error:
        print("Payment Rejected:", error)


    print("\n========== DRIVER ACCOUNT ==========")

    driver = DriverAccount("John", "ABC-1234")

    print(driver.get_rating_info())


    driver.add_rating(4.0)
    driver.add_rating(5.0)
    driver.add_rating(3.0)

    print(driver.get_rating_info())

    print("\n========== INVALID RATING TEST ==========")

    try:
        driver.add_rating(10.0)

    except ValueError as error:
        print("Rating Rejected:", error)


    print("\n========== STANDARD RIDES ==========")

    standard1 = StandardRide(5)
    standard2 = StandardRide(10)

    print("\n========== PREMIUM RIDES ==========")

    premium1 = PremiumRide(5, "Sandwich")
    premium2 = PremiumRide(10, "Orange Juice")


    print("\n========== FRIDAY NIGHT RIDE QUEUE ==========")

    friday_night_queue = [ standard1, premium1, standard2, premium2 ]

    dispatcher = RideDispatcher()

    print("\n========== DISPATCHER PROCESSING ==========")

    dispatcher.process_ride_queue(friday_night_queue)

    print("\n========================================")
    print("             FINAL SUMMARY")
    print("========================================")

    print( f"Passenger Wallet: Php " f"{passenger.get_wallet_balance():.2f}")

    print(driver.get_rating_info())

    print("\nPRACTICAL 1 AND 2 COMPLETE!")
    print("========================================")
