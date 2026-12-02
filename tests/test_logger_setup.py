import importlib
import logging

import pytest

from src import logger_setup


DEFAULT_MESSAGE_FORMAT = "%(asctime)s %(filename)s %(levelname)s: %(message)s"
DEFAULT_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

@pytest.fixture(autouse=True)
def isolated_env(monkeypatch, capsys, tmp_path):
    """Для тестов используем "изолированное" окружение, чтобы не использовались существующие настройки."""
    import dotenv

    # Блокируем load_dotenv() во избежания использования существующего .env
    monkeypatch.setattr(dotenv, "load_dotenv", lambda *args, **kwargs: None)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("LOG_MESSAGE_FORMAT", raising=False)
    monkeypatch.delenv("LOG_DATE_FORMAT", raising=False)

    # Перезагрузка после chdir — заново создаётся папка "logs" уже во временном пути (tmp_path) текущего теста
    importlib.reload(logger_setup)

    # Убираем предупреждения, возникшие при перезагрузке в фикстуре
    capsys.readouterr()

    yield

    for name in list(logging.Logger.manager.loggerDict):
        obj = logging.Logger.manager.loggerDict[name]

        if isinstance(obj, logging.Logger):
            for handler in list(obj.handlers):
                handler.close()

                obj.removeHandler(handler)


def test_scenario_log_message_format_missing(monkeypatch, capsys):
    """Не задана переменная LOG_MESSAGE_FORMAT."""
    monkeypatch.setenv("LOG_DATE_FORMAT", DEFAULT_DATE_FORMAT)

    importlib.reload(logger_setup)

    captured = capsys.readouterr()
    assert logger_setup.LOG_MESSAGE_FORMAT == DEFAULT_MESSAGE_FORMAT
    assert "LOG_MESSAGE_FORMAT" in captured.out
    assert "LOG_DATE_FORMAT" not in captured.out


def test_scenario_log_date_format_missing(monkeypatch, capsys):
    """Не задана переменная LOG_DATE_FORMAT."""
    monkeypatch.setenv("LOG_MESSAGE_FORMAT", DEFAULT_MESSAGE_FORMAT)

    importlib.reload(logger_setup)

    captured = capsys.readouterr()
    assert logger_setup.LOG_DATE_FORMAT == DEFAULT_DATE_FORMAT
    assert "LOG_DATE_FORMAT" in captured.out
    assert "LOG_MESSAGE_FORMAT" not in captured.out


def test_scenario_existing_handlers_are_cleared():
    """Очистка существующих обработчиков."""
    logger = logger_setup.setup_logger("scenario_handlers")
    assert len(logger.handlers) == 1

    logger.addHandler(logging.StreamHandler())
    assert len(logger.handlers) == 2

    logger_setup.setup_logger("scenario_handlers")
    assert len(logger.handlers) == 1
