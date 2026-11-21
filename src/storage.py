import csv
import os


def save_b_csv(books, filepath="data/price.csv"):
	os.makedirs(os.path.dirname(filepath),  exist_ok=True)
	file_ex = os.path.isfile(filepath)

	with open(filepath, mode="a",newline = "", encoding = "utf-8") as file:
		writer  = csv.DictWriter(
			file,
			fieldnames=["title","price","rating","availability"]
		)
		if not file_ex or os.path.getsize(filepath) == 0:
			writer.writeheader()

		for book in books:
			writer.writerow(book)
	print(f"Saved {len(books)} books  to {filepath}")


if __name__ == "__main__":
	from scraper import scrape_book
	books = scrape_book()
	save_b_csv(books)
