
from passenger import PassengerAccount
from driver import DriverAccount


def main():
    print("================================")
    print("       RIDESHARE SYSTEM         ")
    print("================================")

    # Create passenger
    passenger = PassengerAccount("Hadassah")

    # Create driver
    driver = DriverAccount("Alex", "ABC-1234")

    print("\n--- PASSENGER WALLET ---")

    passenger.top_up_wallet(500)

    print("\n--- DRIVER INFORMATION ---")

    driver.add_rating(5.0)
    print(driver.get_rating_info())

    print("\n--- TEST 1: NEGATIVE TOP-UP ---")

    try:
        passenger.top_up_wallet(-100)
    except ValueError as error:
        print("Error:", error)

    print("\n--- TEST 2: INSUFFICIENT FUNDS ---")

    try:
        passenger.pay_for_ride(1000)
    except ValueError as error:
        print("Error:", error)

    print("\n--- TEST 3: VALID PAYMENT ---")

    passenger.pay_for_ride(150)

    print("\n--- TEST 4: INVALID DRIVER RATING ---")

    try:
        driver.add_rating(10)
    except ValueError as error:
        print("Error:", error)

    print("\n--- FINAL INFORMATION ---")

    print(driver.get_rating_info())
    print(
        f"Passenger balance: Php "
        f"{passenger.get_wallet_balance():.2f}"
    )

    print("\nSystem testing completed!")


if __name__ == "__main__":
    main()
