from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

PRIORITY_CHOICES = [
    ('low', 'Low'),
    ('med', 'Medium'),
    ('high', 'High'),
]

class Task(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='med')
    completed = models.BooleanField(default=False)
    reminder = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['completed', 'due_date', '-created']

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        return bool(self.due_date and not self.completed and self.due_date < timezone.now())

class SpecialDay(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='special_days')
    name = models.CharField(max_length=200)
    date = models.DateField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} on {self.date}"

class Hobby(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hobbies')
    name = models.CharField(max_length=100)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.name

class FavoritePerson(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    name = models.CharField(max_length=200)
    birthday = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.name
