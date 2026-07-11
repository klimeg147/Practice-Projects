import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        return soup
    else:
        print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
        return None

def save_data_to_file(data, filename):
    with open(filename, 'w', encoding ="utf-8") as file:
        file.write(data)


def main():
    url = "https://example.com"
    soup = scrape_website(url)

    if soup:
        collected_lines = []

        collected_lines.append("Заголовки________________________________")
        for tag_name in ["h1", "h2", "h3", "h4", "h5", "h6"]:
            headings = soup.find_all(tag_name)
            for h in headings:
                text = h.get_text().strip()
                collected_lines.append(f"[{tag_name.upper()}]: {text}")

        collected_lines.append("\nАбзацы___________________________________")
        paragraphs = soup.find_all("p")
        for p in paragraphs:
            text = p.get_text().strip()
            if text:
                collected_lines.append(text)

        collected_lines.append("\nВсе_Ссылки________________________________")
        links = soup.find_all("a")
        for link in links:
            link_text = link.get_text().strip()
            link_url = link.get('href', 'Нет ссылки')
            collected_lines.append(f"Текст: {link_text} -> URL: {link_url}")

        final_data = "\n".join(collected_lines)

        save_data_to_file(final_data, "detailed_parsed_data.txt")
        print("Данные успешно сохранены в файл detailed_parsed_data.txt")


if __name__ == "__main__":
    main()