import csv
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from puzzles.models import Question

LEVELS = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}


class Command(BaseCommand):
    help = "Load questions from data/questions.csv (images are in media/puzzles/)"

    def handle(self, *args, **options):
        csv_path = settings.BASE_DIR / "data" / "questions.csv"
        if not csv_path.exists():
            raise CommandError(f"File not found: {csv_path}")

        rows, errors, seen = [], [], set()
        with open(csv_path, encoding="utf-8-sig", newline="") as f:
            for line_no, row in enumerate(csv.DictReader(f), start=2):
                try:
                    number = int(row["number"].strip())
                    image = row["image"].strip()
                    answer = int(row["answer"].strip())
                    level = LEVELS[row["difficulty"].strip().lower()]
                except (KeyError, ValueError, AttributeError):
                    errors.append(f"Line {line_no}: please check number, image, answer, difficulty")
                    continue
                if not 1 <= number <= 100:
                    errors.append(f"Line {line_no}: number must be 1 to 100")
                elif number in seen:
                    errors.append(f"Line {line_no}: number {number} is repeated")
                elif not (settings.MEDIA_ROOT / "puzzles" / image).exists():
                    errors.append(f"Line {line_no}: image not found: media/puzzles/{image}")
                else:
                    seen.add(number)
                    rows.append((number, f"puzzles/{image}", answer, level))

        if errors:                      # change nothing if the file has a mistake
            raise CommandError("\n".join(errors))

        Question.objects.exclude(order__in=seen).delete()   # CSV is the master list
        for number, image, answer, level in rows:
            Question.objects.update_or_create(
                order=number,
                defaults={"image": image, "correct_answer": answer, "difficulty": level},
            )
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(rows)} questions"))
