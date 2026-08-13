import os
import sys
import pathlib
import django

# Ensure project root is on sys.path so 'taskmanager' imports work
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from tasks.models import Task


def run():
    username = 'smoketest'
    password = 'Testpass123'
    # cleanup existing
    User.objects.filter(username=username).delete()
    user = User.objects.create_user(username=username, password=password)

    client = Client()
    logged = client.login(username=username, password=password)
    print('login ok:', logged)

    # create task
    resp = client.post('/tasks/create/', {
        'title': 'Smoke Task',
        'description': 'Created by smoke test',
        'priority': 'high',
        'due_date': '',
        'status': 'pending',
    }, follow=True)
    print('create status:', resp.status_code)
    tasks = Task.objects.filter(user=user)
    print('tasks count after create:', tasks.count())

    if tasks.exists():
        t = tasks.first()
        # update
        resp = client.post(f'/tasks/{t.pk}/edit/', {
            'title': 'Smoke Task Updated',
            'description': t.description,
            'priority': t.priority,
            'due_date': '',
            'status': t.status,
        }, follow=True)
        print('update status:', resp.status_code)
        t.refresh_from_db()
        print('title after update:', t.title)

        # toggle
        resp = client.post(f'/tasks/{t.pk}/toggle/', follow=True)
        print('toggle status code:', resp.status_code)
        t.refresh_from_db()
        print('status after toggle:', t.status)

        # delete
        resp = client.post(f'/tasks/{t.pk}/delete/', follow=True)
        print('delete status code:', resp.status_code)
        print('tasks count after delete:', Task.objects.filter(user=user).count())

    # API check
    resp = client.get('/api/tasks/')
    print('api tasks status:', resp.status_code)
    print('api body:', getattr(resp, 'content', b'')[:200])


if __name__ == '__main__':
    run()
