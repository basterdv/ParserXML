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
