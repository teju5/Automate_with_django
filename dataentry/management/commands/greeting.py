from django.core.management.base import BaseCommand


# proposed command = python manage.py greeting name ex john
# proposed output = Hi {name}, Good Morning

class Command(BaseCommand):
    help = 'Greets the user'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str, help="specifies user name")

    def handle(self, *args, **kwargs):
        #logic
        name = kwargs['name']
        greeting = f'hi {name}, Good Morning !'
        self.stdout.write(greeting)
        #self.stderr.write(greeting)   err means error
        self.stderr.write(self.style.SUCCESS(greeting))