

import requests

# URLs for the geocoding and weather APIs
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


#Find the city function
def find_city(name):
    params = {"name": name, "count": 1}         #Searches for the name and return 1 result
    response = requests.get(GEO_URL, params=params, timeout=10)         #Sends question to website and waits for response until 10 seconds
    response.raise_for_status()         #Checks if website finds a problem and raises an error if it does
    results = response.json().get("results")            #.json turns reply into python dictionary and .getResults gets the result from the dictionary
    if not results:         #If there is no results it returns none
        return None
    return results[0]           #Gives the first result from the list of results


#Find the weather function
def get_weather(latitude, longitude):           #Finds weather based on latitude and longitude
    params = {          #Order of parameters to send to the website
        "latitude": latitude,           #Say where to find weather
        "longitude": longitude,         #Say where to find weather
        "current": "temperature_2m,wind_speed_10m,weather_code",            #Say what weather information to retrieve
        "temperature_unit": "fahrenheit",           #Say what unit to use for temperature
        "wind_speed_unit": "mph",           #Say what unit to use for wind speed
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)         #Sends question to website and waits for response until 10 seconds
    response.raise_for_status()         #Checks if website finds a problem and gives an error if it does
    return response.json()["current"]           #Returns the current weather information from the response


#Function to describe the weather
def describe(code):         #Gives a description of the weather based on the weather code
    if code == 0:           #If the weather code is 0 it returns clear
        return "Clear"
    if code in (1, 2, 3):           #If the weather code is 1, 2, or 3 it returns partly cloud to overcast
        return "Partly cloud to overcast"
    if code in (45, 48):            #If the weather code is 45 or 48 it returns foggy
        return "Foggy"
    if code in (51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82):
        return "Rainy"          #If the weather code is 51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, or 82 it returns rainy
    if code in (71, 73, 75, 77, 85, 86):
        return"Snowy"           #If the weather code is 71, 73, 75, 77, 85, or 86 it returns snowy
    if code in (95, 96, 99):
        return "Thunderstorms"
    return "Unknown"            #If the weather code is not in any of the above it returns unknown



#Main function to run the program
def main():
    while True:         #Keeps the program running until the user decides to exit
        name = input("Enter a city: ").strip()          #Asks the user to enter a city and removes any extra spaces from the input
        try:            #Tries to find the city and get the weather information
            city = find_city(name)          #Finds the city based on the name entered by the user
            if city is None:            #If the city is not found it prints message below
                print("City not found. Check the spelling.")
            else:           #If the city is found it gets the weather information and prints it
                weather = get_weather(city["latitude"], city["longitude"])          #Gets the weather information based on the latitude and longitude of the city
                print(f"\n{city['name']}, {city.get('admin1', '')}, {city.get('country', '')}")         #Prints the name of the city, state, and country
                print(f"Temperature: {weather['temperature_2m']}°F")            #Prints the temperature in Fahrenheit
                print(f"Wind: {weather['wind_speed_10m']} mph")         #Prints the wind speed in miles per hour
                print(f"Conditions: {describe(weather['weather_code'])}")           #Prints the weather conditions based on the weather code
        except requests.RequestException as error:          #If there is an error with the request it prints message below
            print("Couldn't reach the weather service. Try again.")
            print("Details:", error)            #Prints the details of the error

        if input("\nCheck another city? (y/n) ").strip().lower() != "y":            #Asks the user if they want to check another city and if they enter anything other than "y" it breaks the loop and exits the program
            break           #Ends the loop and exits the program
main()          #Runs the main function to start the program



    
