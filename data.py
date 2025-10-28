import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE","rest_framework_apiview.settings")

import django 

django.setup()

#--------------------------------------------------------------------------------------------------------------
from app.models import *
from faker import Faker
import random
data=Faker()

for i in range(50):
    en=random.randint(1,1000)
    enam=data.name()
    sal=random.choice([10000,12000,130000,140000])
    eadd=data.address()
    ra=Employee.objects.get_or_create(eno=en,ename=enam,esal=sal,eaddr=eadd)[0]
    ra.save()
    print(en,enam,sal,eadd)


for i in range(50):
    album_name=data.sentence(nb_words=3)
    artist=data.name()
    album=Album.objects.get_or_create(album_name=album_name,artist=artist)[0]
    album.save()
    no_of_tracks=random.randint(5,15)
    for j in range(1,no_of_tracks+1):
        title=data.sentence(nb_words=4)
        duration=random.randint(100,400)
        track=Track.objects.get_or_create(album=album,order=j,title=title,duration=duration)[0]
        track.save()
        print(album_name,artist,title)




