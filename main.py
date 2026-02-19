import json
import logging
import sys
import threading
from tkinter import filedialog

from parsers.excel import ExcelParser
from ui import AppGui


def load_config():
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # Fallback (дефолтные настройки), если файла нет
        return {"app_name": "Parser", "log_file": "app.log", "theme": {"width": 800, "height": 500}}


CONFIG = load_config()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler(CONFIG["log_file"], encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


class AppController:
    def __init__(self):
        self.view = AppGui()
        self.parser = ExcelParser()
        self.view.btn_load.configure(command=self._start_import)

    def _start_import(self):
        path = filedialog.askopenfilename(filetypes=[("Excel", "*.xlsx")])
        if path:
            self.view.btn_load.configure(state="disabled")
            threading.Thread(target=self._run_task, args=(path,), daemon=True).start()

    def _run_task(self, path):
        try:
            # Передаем функцию обновления UI в логику
            headers, data = self.parser.parse(
                path,
                progress_callback=lambda p: self.view.after(0, self.view.update_progress, p)
            )
            self.view.after(0, self.view.update_table, headers, data)
        finally:
            self.view.after(0, lambda: self.view.btn_load.configure(state="normal"))

    def run(self):
        self.view.mainloop()

if __name__ == "__main__":
    AppController().run()