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
    client = Client()

    # Admin access check
    admin_user = User.objects.filter(username='admin').first()
    if not admin_user:
        print('Admin user not found')
        return
    logged = client.login(username='admin', password='AdminPass123!')
    print('admin login ok:', logged)
    resp = client.get('/admin/')
    print('admin index status:', resp.status_code)
    client.logout()

    # User A and User B isolation test
    User.objects.filter(username='usera').delete()
    User.objects.filter(username='userb').delete()
    usera = User.objects.create_user('usera', password='UserAPass1')
    userb = User.objects.create_user('userb', password='UserBPass1')

    # usera creates a task
    client.login(username='usera', password='UserAPass1')
    resp = client.post('/tasks/create/', {'title': 'A Task', 'description': 'owned by A', 'priority': 'low', 'status': 'pending'}, follow=True)
    print('usera create status:', resp.status_code)
    client.logout()

    # userb should not see usera's task via API
    client.login(username='userb', password='UserBPass1')
    resp = client.get('/api/tasks/')
    print('userb api list status:', resp.status_code, 'body:', resp.content[:200])
    # userb cannot edit usera's task (attempt first task id)
    t = Task.objects.filter(user=usera).first()
    if t:
        resp = client.post(f'/tasks/{t.pk}/edit/', {'title': 'Hacked', 'description': t.description, 'priority': t.priority, 'status': t.status}, follow=True)
        print('userb edit attempt status (should be 403 or redirect):', resp.status_code)
    client.logout()

    # API CRUD for owner
    client.login(username='usera', password='UserAPass1')
    resp = client.get('/api/tasks/')
    print('usera api list status:', resp.status_code, 'body:', resp.content[:200])
    # cleanup
    Task.objects.filter(user=usera).delete()
    User.objects.filter(username__in=['usera','userb']).delete()
    print('final test completed')


if __name__ == '__main__':
    run()
