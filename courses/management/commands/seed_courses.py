from django.core.management.base import BaseCommand
from courses.models import Course
from faker import Faker
import random

class Command(BaseCommand):
    help = 'Generate fake courses'

    # ✅ ADD THIS (new part)
    def add_arguments(self, parser):
        parser.add_argument('total', type=int, help='Number of courses')

    def handle(self, *args, **kwargs):
        total = kwargs['total']  # ✅ get number from terminal
        fake = Faker()

        for _ in range(total):
            Course.objects.create(
                title=fake.sentence(nb_words=4),
                description=fake.text(),
                instructor_id=random.randint(1, 5),
                video_url=f"https://example.com/{fake.word()}",
            )

        self.stdout.write(self.style.SUCCESS(f'✅ {total} courses created!'))