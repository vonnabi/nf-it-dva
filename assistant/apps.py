import os

from django.apps import AppConfig


class AssistantConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'assistant'
    verbose_name = 'AI-помощник'

    def ready(self):
        # запускаем планировщик автозадач (только в основном процессе runserver)
        if os.environ.get('RUN_MAIN') == 'true':
            from . import scheduler
            scheduler.start()
