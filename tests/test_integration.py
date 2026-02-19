import pytest
from unittest.mock import MagicMock, patch
from main import AppController


class TestAppIntegration:
    @pytest.fixture
    def app(self):
        """Инициализация контроллера (UI + Logic)."""
        # Важно: для тестов на CI/CD без дисплея может потребоваться виртуальный фреймбуфер
        controller = AppController()
        yield controller
        # Закрываем окно после теста, чтобы не плодить процессы
        controller.view.destroy()

    def test_full_flow_success(self, app):
        """Проверка цепочки: Клик -> Парсинг -> Отображение."""

        # 1. Данные-заглушки
        mock_headers = ["ID", "Task"]
        mock_data = [(1, "Test logic"), (2, "Write tests")]

        # 2. Мокаем выбор файла и сам парсер
        with patch("tkinter.filedialog.askopenfilename", return_value="test.xlsx"), \
                patch.object(app.parser, "parse", return_value=(mock_headers, mock_data)):
            # Эмулируем нажатие кнопки "Загрузить"
            app.view.btn_load.invoke()

            # Принудительно обновляем Tkinter, чтобы он обработал события
            app.view.update()

            # 3. Проверки (Assertions)
            # Проверяем, что заголовки в Treeview обновились
            assert app.view.tree["columns"] == tuple(mock_headers)

            # Проверяем количество строк в таблице
            children = app.view.tree.get_children()
            assert len(children) == 2

            # Проверяем содержимое первой строки
            first_row_values = app.view.tree.item(children[0])["values"]
            # Tkinter может вернуть числа как строки или наоборот, приводим к str для надежности
            assert str(first_row_values[0]) == "1"
            assert first_row_values[1] == "Test logic"

    def test_flow_with_error(self, app):
        """Проверка реакции UI на ошибку парсинга."""
        with patch("tkinter.filedialog.askopenfilename", return_value="bad.xlsx"), \
                patch.object(app.parser, "parse", side_effect=RuntimeError("Parsing failed")), \
                patch("tkinter.messagebox.showerror") as mock_error:
            app.view.btn_load.invoke()
            app.view.update()

            # Проверяем, что пользователю показали окно с ошибкой
            mock_error.assert_called_once_with("Error", "Parsing failed")
