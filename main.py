import requests
from fake_headers import Headers
from bs4 import BeautifulSoup

# Притворяемся браузером
header = Headers()
headers = header.generate()


def get_soup(url, headers):
    '''
    Получение текста страницы для дальнейшего форматирования
    '''
    response = requests.get(url, headers=headers)
    return BeautifulSoup(response.text, 'html.parser')


def contains_any_word(text, words_list):
    '''
    Поиск хотя бы одного слова из списка с тексте
    '''
    return any(word in text for word in words_list)


def get_text(raw_elements):
    '''
    Сбор в одну строчку всего текста их сырого элемента
    '''
    if not raw_elements:
        return ""
    parts_of_text = [elem.text for elem in raw_elements]
    text = ' '.join(parts_of_text)
    return text.lower()


# Список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Базовая страница сайта
main_url = "https://habr.com"

# Целевая страница для парсинга
url_for_parsing = f"{main_url}/ru/articles/"

# Получение ссылок всех статей со страницы
article_urls = get_soup(url_for_parsing, headers).find_all(
    attrs={"class": "tm-title__link"})

for article_url in article_urls:
    # Ссылкаа на статью
    url = f"{main_url}{article_url['href']}"

    # Полный текст статьи
    article_soup = get_soup(url, headers)
    raw_article_text = article_soup.find_all(
        attrs={"class": "article-formatted-body"})
    article_text = get_text(raw_article_text)

    # Вывод времени, названия статьи и ссылки, если статья содержит ключечвые слова
    if contains_any_word(article_text, KEYWORDS):
        # Дата выхода статьи
        post_date = article_soup.find('time').get('title')

        # Название статьи
        article_name = article_soup.find('h1').text

        print(f'{post_date} – {article_name} – {url}')
