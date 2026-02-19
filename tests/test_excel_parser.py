import pytest
import logging
from unittest.mock import MagicMock, patch
from parsers.excel import ExcelParser


class TestExcelParser:

    @pytest.fixture
    def parser(self):
        return ExcelParser()

    def test_parse_success(self, parser):
        """Проверка корректного парсинга данных."""
        # Настраиваем мок для workbook и sheet
        mock_wb = MagicMock()
        mock_sheet = mock_wb.active

        # Данные, которые якобы вернутся из Excel (заголовки + 1 строка)
        mock_sheet.values = [
            ("Name", "Age"),
            ("Alice", 30),
            ("Bob", 25)
        ]

        with patch("openpyxl.load_workbook", return_value=mock_wb):
            headers, data = parser.parse("fake_path.xlsx")

            assert headers == ["Name", "Age"]
            assert len(data) == 2
            assert data[0] == ("Alice", 30)

    def test_parse_empty_file(self, parser):
        """Проверка поведения при пустом файле."""
        mock_wb = MagicMock()
        mock_sheet = mock_wb.active
        mock_sheet.values = []  # Пустой файл

        with patch("openpyxl.load_workbook", return_value=mock_wb):
            headers, data = parser.parse("empty.xlsx")

            assert headers == []
            assert data == []

    def test_parse_error(self, parser):
        """Проверка выброса исключения при ошибке чтения."""
        with patch("openpyxl.load_workbook", side_effect=Exception("File not found")):
            with pytest.raises(RuntimeError) as excinfo:
                parser.parse("missing.xlsx")

            assert "Ошибка Excel" in str(excinfo.value)

    def test_parse_logging(parser, caplog):
        with caplog.at_level(logging.INFO):
            parser.parse("fake.xlsx") # При условии использования мока
            assert "Начало парсинга" in caplog.text
