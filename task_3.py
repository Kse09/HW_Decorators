"""
Я использовала код из задания по веб-скраппингу.
Репозиторий - https://github.com/Kse09/HW_web_scrapping
"""

import requests
from bs4 import BeautifulSoup
from fake_headers import Headers
from datetime import datetime
from task_2 import logger


KEYWORDS = ['дизайн', 'фото', 'web', 'python']


def get_headers():
    return Headers(browser='chrome', os='win').generate()


@logger('habr_parser.log')
def parse_habr():
    url = 'https://habr.com/ru/all/'

    response = requests.get(url, headers=get_headers())
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('article', class_='tm-articles-list__item')

    print(f"Найдено статей: {len(articles)}")
    print("Ключевые слова:", ', '.join(KEYWORDS))
    print("-" * 80)

    found_articles = []

    for article in articles:
        title_element = article.find('a', class_='tm-title__link')
        title = title_element.text.strip()
        link = 'https://habr.com' + title_element['href']

        time_element = article.find('time')
        date = time_element['datetime']
        date_formatted = datetime.fromisoformat(date).strftime('%d.%m.%Y %H:%M')

        preview_element = article.find('div', class_='article-formatted-body')
        if preview_element:
            preview_text = preview_element.text.strip().lower()
        else:
            preview_element = article.find('div', class_='tm-article-body')
            preview_text = preview_element.text.strip().lower() if preview_element else ''

        tags = article.find_all('a', class_='tm-tags-list__link')
        tags_text = ' '.join([tag.text.strip().lower() for tag in tags])

        hubs = article.find_all('a', class_='tm-hubs-list__link')
        hubs_text = ' '.join([hub.text.strip().lower() for hub in hubs])

        full_text = f"{title.lower()} {preview_text} {tags_text} {hubs_text}"

        found_keywords = [keyword for keyword in KEYWORDS if keyword.lower() in full_text]

        if found_keywords:
            found_articles.append({
                'date': date_formatted,
                'title': title,
                'link': link,
                'keywords': found_keywords
            })

            print(f"{date_formatted} – {title} – {link}")
            print(f"  Найдены ключевые слова: {', '.join(found_keywords)}")
            print()

    print("-" * 80)
    print(f"Всего найдено подходящих статей: {len(found_articles)}")


    return found_articles


@logger('habr_parser.log')
def get_headers():
    return Headers(browser='chrome', os='win').generate()


def main():
    parse_habr()


if __name__ == "__main__":
    main()