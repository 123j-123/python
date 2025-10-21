# main.py

def calculate_carbon_footprint(electricity_kwh, car_km, flights_hours):
    # Emission factors (example values)
    electricity_emission = 0.5  # kg CO2 per kWh
    car_emission = 0.2  # kg CO2 per km
    flight_emission = 90  # kg CO2 per flight hour

    total_emissions = (
        electricity_kwh * electricity_emission +
        car_km * car_emission +
        flights_hours * flight_emission
    )
    return total_emissions

def main():
    print("Welcome to the Carbon Footprint Calculator!")
    electricity = float(input("Enter your monthly electricity usage (kWh): "))
    car = float(input("Enter your monthly car travel distance (km): "))
    flights = float(input("Enter your flight hours this month: "))

    footprint = calculate_carbon_footprint(electricity, car, flights)
    print(f"\nYour estimated monthly carbon footprint is: {footprint:.2f} kg CO2")

if __name__ == "__main__":
    main()
