import urllib.request
import sys

url = 'http://127.0.0.1:8000/'
try:
    r = urllib.request.urlopen(url, timeout=3)
    print('OK', r.status)
except Exception as e:
    print('ERR', e)
    sys.exit(2)
