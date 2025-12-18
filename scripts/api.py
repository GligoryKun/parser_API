import requests
import logging
from time import sleep

API_TEMPLATE = 'https://www.wildberries.ru/__internal/u-search/exactmatch/ru/common/v18/search?ab_testing=false&ab_testing=false&appType=1&curr=rub&dest=-1257786&hide_dtype=9;11&hide_vflags=4294967296&inheritFilters=false&lang=ru&page={page}&query={query}&resultset=catalog&sort=popular&spp=30&suppressSpellcheck=false'

def create_session(cookies: dict) -> requests.Session:
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
        "Referer": "https://www.wildberries.ru/",
    })

    session.cookies.update(cookies)
    return session

def parse_products(session: requests.Session, query: str)-> list:
    products = []

    url = API_TEMPLATE.format(page=1, query=query)
    response = session.get(url, timeout=20)
    response.raise_for_status()

    data = response.json()
    pages = (data['total'] + 99) // 100

    logging.info(f'Найдено {pages} страниц')

    for page in range(1, pages+1):
        sleep(2)
        url = API_TEMPLATE.format(page=page, query=query)
        response = session.get(url, timeout=20)

        if response.status_code != 200:
            logging.warning(f'Страница {page} не получена')
            continue

        data = response.json()

        for item in data['products']:
            product_id = item['id']
            products.append({
                "Name": item["name"],
                "Price": item["sizes"][0]["price"]["product"] / 100,
                "Brand": item["brand"],
                "Link": f"https://www.wildberries.ru/catalog/{product_id}/detail.aspx"
            })

    return products






