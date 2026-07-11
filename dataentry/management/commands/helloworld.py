from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = "prints Helo World"

    def handle(self, *args, **kwargs):
        # we write logic
        self.stdout.write('Hello world')