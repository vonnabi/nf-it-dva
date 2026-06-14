from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Перевірити розклад автозавдань (для cron); --force запускає розподіл негайно'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force', action='store_true',
            help='Створити й розподілити завдання негайно, не перевіряючи розклад',
        )

    def handle(self, *args, **options):
        if options['force']:
            from assistant.auto import run_generation
            result = run_generation()
        else:
            from assistant.auto import run_if_due
            run_if_due()
            result = 'Розклад автозавдань перевірено.'
        self.stdout.write(self.style.SUCCESS(result))
