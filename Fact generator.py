import requests


url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"


def get_random_fact():
    try:
        response = requests.get(url)
        if response.status_code == 200:
            fact_data = response.json()
            print("\nDid you know? ")
            print(fact_data["text"])
            print()
        else:
            print("Error")
    except requests.exceptions.RequestException:
        print("Check your network connection")

while True:
    user_input = input("Press enter to get a random fact or type 'q' to exit")
    if user_input.lower() == "q":
        print("Goodbye!")
        break

    get_random_fact()    