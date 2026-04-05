import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learning_log.settings')

import django 
django.setup()

from MainApp.models import Topic, Entry

#view topics
topics = Topic.objects.all()
for t in topics:
    print(t.id, t.text, t.date_added)

t = Topic.objects.get(id=1)
print(t.text)
print(t.date_added)


#view entries
entries = Entry.objects.filter(topic=t)
for e in entries:
    print(e)