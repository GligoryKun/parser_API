import json
import logging
from time import sleep
from pathlib import Path
from browser import get_wb_cookies
from api import create_session, parse_products


def create_folders():
    data_dir = Path.cwd() / "data_files"
    logs_dir = Path.cwd() / "logs"

    data_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)

    return data_dir, logs_dir

data_path, logs_path = create_folders()

logging.basicConfig(
    filename = logs_path / "parser.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def save_json(data : list, file_name):
    path = data_path / file_name
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def main():
    logging.info('Запуск парсера')

    cookie = get_wb_cookies()
    session = create_session(cookie)

    products = parse_products(session=session, query='telecaster электрогитара')

    save_json(products, file_name='products_json.json')

if __name__ == "__main__":
    main()