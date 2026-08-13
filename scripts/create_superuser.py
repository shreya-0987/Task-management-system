import os
import sys
import pathlib

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')

import django
django.setup()

from django.contrib.auth import get_user_model


def run():
    User = get_user_model()
    username = 'admin'
    email = 'admin@example.com'
    password = 'AdminPass123!'
    if User.objects.filter(username=username).exists():
        print('Superuser already exists')
        return
    User.objects.create_superuser(username=username, email=email, password=password)
    print('Superuser created:', username)


if __name__ == '__main__':
    run()
