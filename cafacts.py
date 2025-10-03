import requests 
def get_random_catfacts():
    url = "https://catfact.ninja/fact"
    response = requests.get(url)
    if response.status_code == 200:
        print("Full JSON Response:{response.json}")


        cat_fact= response.json()
        return f"{cat_fact['fact']} - {cat_fact['length']}"
    else:
        return "Failure to retrieve the cat joke"
def main():
  print("This is a random cat fact generator")
  while True:
    user_input = input("Press Enter to get a new cat fact or press 'q'/'exit'").strip().lower()


    if user_input in ("q","exit"):
       print("Bye👋😀👋")
       break
    
    catfact = get_random_catfacts()
    print(catfact)

if __name__ == "__main__":
    main()  