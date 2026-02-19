# 🚀 ParserXML
![Build Status](https://github.com)
![Python Version](https://img.shields.io)

Современный многопоточный парсер Excel на **CustomTkinter** с архитектурой SOLID.

## 🛠 Технологии
- **UI:** CustomTkinter (Modern Dark Theme)
- **Logic:** Openpyxl (Async Stream Parsing)
- **Architecture:** Controller/View/Service layers
- **Testing:** Pytest + Mocks
- **CI/CD:** GitHub Actions

## 📦 Как запустить
1. Клонируйте: `git clone https://github.com`
2. Установите зависимости: `pip install -r requirements.txt`
3. Запустите: `python main.py`

## 🔨 Сборка
Просто запушьте код в `main`, и GitHub Actions соберет `.exe` автоматически, либо запустите локально:
`python build.py`

## Структура проекта

````
ParserXML/
├── parsers/
│   ├── __init__.py
│   ├── base.py                 # Абстрактный интерфейс
│   ├── excel.py                # Реализация для XLSX
│   └── csv_p.py                # (Опционально) Реализация для CSV
├── tests/
│   ├── __init__.py
│   ├── test_excel_parser.py    #  Тест парсера
│   └── test_integration        # Интеграционный тест
├── .gitignore 
├── config.json                 # Файл конфигурации
├── ui.py                       # View
├── main.py                     # Controller (связка)
└── requirements.txt
````

### Для тестов просто выполни команду в корне проекта:
- bash
````
pytest
````
