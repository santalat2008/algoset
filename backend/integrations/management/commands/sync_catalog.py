from django.core.management.base import BaseCommand

from integrations.tasks import sync_catalog


class Command(BaseCommand):
    help = "Import the public problem lists of Codeforces and Robocontest (metadata and links)."

    def handle(self, *args, **opts):
        for platform, count in sync_catalog().items():
            self.stdout.write(f"{platform}: {'failed' if count is None else f'{count} problems'}")
