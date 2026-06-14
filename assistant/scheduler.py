"""Фоновый планировщик: проверяет раз в минуту, не пора ли раздать автозадачи.
Работает внутри runserver. Для продакшена — cron: python manage.py autotasks"""
import threading
import time

_started = False


def start():
    global _started
    if _started:
        return
    _started = True
    threading.Thread(target=_loop, daemon=True, name='autotasks').start()


def _loop():
    time.sleep(15)  # ждём, пока Django полностью поднимется
    while True:
        try:
            from .auto import run_if_due as tasks_run_if_due
            tasks_run_if_due()
        except Exception:
            pass  # БД ещё не мигрирована и т.п. — просто ждём дальше
        try:
            from .blog_auto import run_if_due as blog_run_if_due
            blog_run_if_due()
        except Exception:
            pass
        time.sleep(60)
