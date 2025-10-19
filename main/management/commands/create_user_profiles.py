import os
import sys
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from main.models import UserProfile


class Command(BaseCommand):
    help = 'Create user profiles for all existing users'

    def handle(self, *args, **options):
        users = User.objects.all()
        created_count = 0

        for user in users:
            try:
                profile = user.userprofile
                self.stdout.write(f"پروفایل برای {user.username} از قبل وجود دارد")
            except UserProfile.DoesNotExist:
                UserProfile.objects.create(user=user)
                created_count += 1
                self.stdout.write(f"پروفایل برای {user.username} ایجاد شد")

        self.stdout.write(
            self.style.SUCCESS(f'تعداد {created_count} پروفایل ایجاد شد')
        )