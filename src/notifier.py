def notify_deals(books, max_price=20.0):
	deals =  []


	for book in books:
		clean_price = (str(book["price"]).replace("Â", "").replace("£","").replace("$", "").strip()
	)
	if float(clean_price) <= max_price:
		deals.append(book)

	print(f"\nBooks are at or under {max_price:.2f}: {len(deals)}")
	for book in deals:
		print(f"-{book['title']} ({book['price']}) Rating:  {book['rating']}")
	return deals
