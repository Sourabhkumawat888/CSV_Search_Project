import csv

def search_python_titles(file_path):
    """Find rows with 'python' in the title"""
    python_results = []
    with open(file_path, "r",) as f:
        reader = csv.DictReader(f)
        for row in reader:
            title = row["title"] or ""
            if "python" in title.lower():
                python_results.append(row)
                print(
                    row["id"],
                    row["title"],
                    row["url"],
                    row["num_points"],
                    row["num_comments"],
                    row["author"],
                    row["created_at"],
                    sep=" | "
                )
    print("\nTotal Python matches stored:", len(python_results))


def search_amazon_urls(file_path):
    """Find rows with 'amazon' in the URL"""
    amazon_results = []
    with open(file_path, "r",) as f:
        reader = csv.DictReader(f)
        for row in reader:
            url = row["url"] or ""
            if "amazon" in url.lower():
                amazon_results.append(row)
                print(
                    row["id"],
                    row["title"],
                    row["url"],
                    row["num_points"],
                    row["num_comments"],
                    row["author"],
                    row["created_at"],
                    sep=" | "
                )
    print("\nTotal Amazon matches stored:", len(amazon_results))


if __name__ == "__main__":
    file_name = "hacker_news.csv"
    print("🔍 Searching for Python titles...\n")
    search_python_titles(file_name)

    print("\n🔍 Searching for Amazon URLs...\n")
    search_amazon_urls(file_name)
