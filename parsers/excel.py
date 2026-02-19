import logging
import openpyxl
from .base import BaseParser

# Настраиваем локальный логгер для модуля
logger = logging.getLogger(__name__)


class ExcelParser(BaseParser):
    def parse(self, file_path: str, progress_callback=None):
        wb = openpyxl.load_workbook(file_path, data_only=True)
        sheet = wb.active
        max_row = sheet.max_row

        all_values = []
        headers = []

        for i, row in enumerate(sheet.values):
            if i == 0:
                headers = [str(h) for h in row]
            else:
                all_values.append(row)

            # Обновляем прогресс каждые 100 строк (для производительности)
            if progress_callback and i % 100 == 0:
                progress_callback(i / max_row)

        if progress_callback: progress_callback(1.0)
        return headers, all_values