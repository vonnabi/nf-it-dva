from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Автоблог: обновить даты и при необходимости опубликовать новость (для cron)'

    def handle(self, *args, **options):
        from assistant.blog_auto import run_if_due
        run_if_due()
        self.stdout.write(self.style.SUCCESS('Автоблог отработал.'))
