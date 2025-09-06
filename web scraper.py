import requests 
from bs4 import BeautifulSoup 
from prettytable import PrettyTable 

def scrape_quotes(url="http://quotes.toscrape.com/"):
    response = requests.get(url)
    if response.status_code != 200:
        print("Failed to fetch the website")
        return 
    
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    table = PrettyTable(["Author", "Quote", "Tags"])

    for q in quotes:
        text = q.find("span",class_="text").get_text()
        author = q.find("small", class_="author").get_text()
        tags = [tag.get_text() for tag in q.find_all("a", class_="tag")]

        table.add_row([author, text, ", ".join(tags)])

    print(table)

def interactive_scraper():
    while True:
        print("\n--- Interactive Web Scraper ---")
        print("1. Scrape Quotes (default site)")
        print("2. Enter custom URL")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            scrape_quotes()
        elif choice == "2":
            url = input("Enter full website URL: ")
            scrape_quotes(url)
        elif choice == "3":
            print("Exiting... Goodbye!")
            break 
        else:
            print("Invalid choice. Try again.")

interactive_scraper()