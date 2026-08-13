import os
import sys
import pathlib

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')

import django
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
from tasks.models import Task


def run():
    User = get_user_model()
    # cleanup
    User.objects.filter(username__in=['user1','user2']).delete()
    Task.objects.all().delete()

    user1 = User.objects.create_user('user1', password='User1Pass')
    user2 = User.objects.create_user('user2', password='User2Pass')

    client = Client()

    # user1 creates two tasks
    client.login(username='user1', password='User1Pass')
    resp = client.post('/tasks/create/', {'title': 'User1 Task1', 'description': 'Task1', 'priority': 'medium', 'status': 'pending'}, follow=True)
    resp2 = client.post('/tasks/create/', {'title': 'User1 Task2', 'description': 'Task2', 'priority': 'high', 'status': 'pending'}, follow=True)
    print('user1 create statuses:', resp.status_code, resp2.status_code)
    client.logout()

    # user2 should not see any tasks in UI or API
    client.login(username='user2', password='User2Pass')
    r_ui = client.get('/')
    print('user2 dashboard status:', r_ui.status_code)
    # check that user1's titles are not in dashboard content
    content = r_ui.content.decode('utf-8')
    visible1 = 'User1 Task1' in content or 'User1 Task2' in content
    print('user2 sees user1 tasks in UI?:', visible1)

    r_api = client.get('/api/tasks/')
    print('user2 api status:', r_api.status_code, 'body:', r_api.content[:200])

    # attempt to edit/delete/toggle user1's task
    t = Task.objects.filter(user=user1).first()
    if t:
        edit = client.post(f'/tasks/{t.pk}/edit/', {'title': 'Hacked by user2', 'description': t.description, 'priority': t.priority, 'status': t.status}, follow=True)
        delete = client.post(f'/tasks/{t.pk}/delete/', follow=True)
        toggle = client.post(f'/tasks/{t.pk}/toggle/', follow=True)
        print('user2 edit status:', edit.status_code)
        print('user2 delete status:', delete.status_code)
        print('user2 toggle status:', toggle.status_code)

    client.logout()

    # cleanup
    Task.objects.filter(user=user1).delete()
    User.objects.filter(username__in=['user1','user2']).delete()


if __name__ == '__main__':
    run()
