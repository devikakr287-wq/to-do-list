from django.contrib import admin
from .models import Task, SpecialDay, Hobby, FavoritePerson

admin.site.register(Task)
admin.site.register(SpecialDay)
admin.site.register(Hobby)
admin.site.register(FavoritePerson)
