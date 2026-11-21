from src.scraper import scrape_book
from src.storage import save_b_csv
from src.notifier import notify_deals


def main():
	books = scrape_book()
	save_b_csv(books)
	notify_deals(books, max_price=20.0)



if __name__ == "__main__":
	main()
