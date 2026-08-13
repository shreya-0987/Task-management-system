import os
import sys
import pathlib
import json

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')

import django
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model


def run():
    User = get_user_model()
    User.objects.filter(username__in=['apiuser1','apiuser2']).delete()
    user1 = User.objects.create_user('apiuser1', password='ApiUser1Pass')
    user2 = User.objects.create_user('apiuser2', password='ApiUser2Pass')

    client = Client()

    base = '/api/tasks/'
    print('API base endpoint:', base)

    # Unauthenticated list should redirect or 403 (DRF default is 403)
    r = client.get(base)
    print('Unauthenticated GET /api/tasks/ status:', r.status_code)

    # Authenticated as user1 - create
    client.login(username='apiuser1', password='ApiUser1Pass')
    payload = {'title': 'API Task', 'description': 'Created via API', 'status': 'pending', 'priority': 'low', 'due_date': None}
    r = client.post(base, data=json.dumps(payload), content_type='application/json')
    print('POST /api/tasks/ status:', r.status_code)
    created = r.json() if r.status_code in (200,201) else None
    print('Created object:', created)

    # GET list
    r = client.get(base)
    print('GET /api/tasks/ status:', r.status_code, 'body count:', len(r.json()) if r.status_code==200 else 'N/A')

    # GET detail
    if created:
        detail_url = f"{base}{created['id']}/"
        r = client.get(detail_url)
        print('GET', detail_url, 'status:', r.status_code)

        # PUT update
        upd = {'title': 'API Task Updated', 'description': created.get('description',''), 'status': created.get('status','pending'), 'priority': created.get('priority','low'), 'due_date': created.get('due_date')}
        r = client.put(detail_url, data=json.dumps(upd), content_type='application/json')
        print('PUT', detail_url, 'status:', r.status_code)

        # PATCH partial
        r = client.patch(detail_url, data=json.dumps({'status':'completed'}), content_type='application/json')
        print('PATCH', detail_url, 'status:', r.status_code)

        # DELETE
        r = client.delete(detail_url)
        print('DELETE', detail_url, 'status:', r.status_code)

        # After delete, GET should be 404
        r = client.get(detail_url)
        print('GET after delete', detail_url, 'status:', r.status_code)

    client.logout()

    # Create a fresh task as user1 again to test cross-user access
    client.login(username='apiuser1', password='ApiUser1Pass')
    r = client.post(base, data=json.dumps({'title':'CrossUser','description':'x','status':'pending','priority':'medium'}), content_type='application/json')
    created2 = r.json() if r.status_code in (200,201) else None
    print('Created for cross-user tests:', created2)
    client.logout()

    # user2 attempts to access user1's task
    client.login(username='apiuser2', password='ApiUser2Pass')
    if created2:
        detail2 = f"{base}{created2['id']}/"
        r = client.get(detail2)
        print('user2 GET other task', detail2, 'status:', r.status_code)
        r = client.put(detail2, data=json.dumps({'title':'mal','description':'','status':'pending','priority':'low'}), content_type='application/json')
        print('user2 PUT other task status:', r.status_code)
        r = client.patch(detail2, data=json.dumps({'status':'completed'}), content_type='application/json')
        print('user2 PATCH other task status:', r.status_code)
        r = client.delete(detail2)
        print('user2 DELETE other task status:', r.status_code)

    # cleanup
    client.logout()
    User.objects.filter(username__in=['apiuser1','apiuser2']).delete()


if __name__ == '__main__':
    run()
