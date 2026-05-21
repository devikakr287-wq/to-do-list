from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
from .models import Task, SpecialDay, Hobby, FavoritePerson
from .forms import SignupForm, TaskForm, SpecialDayForm, HobbyForm, FavoritePersonForm


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignupForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def dashboard(request):
    user = request.user
    all_tasks = Task.objects.filter(owner=user)
    tasks = all_tasks.order_by('completed', 'due_date', '-created')[:8]
    upcoming = Task.objects.filter(owner=user, completed=False, due_date__gte=timezone.now()).order_by('due_date')[:5]
    overdue = all_tasks.filter(completed=False, due_date__lt=timezone.now()).count()
    specials = SpecialDay.objects.filter(owner=user).order_by('date')[:5]
    favorites = FavoritePerson.objects.filter(owner=user)[:5]
    priorities = all_tasks.values('priority').annotate(total=Count('id'))
    stats = {
        'total': all_tasks.count(),
        'completed': all_tasks.filter(completed=True).count(),
        'pending': all_tasks.filter(completed=False).count(),
        'overdue': overdue,
    }
    return render(request, 'dashboard.html', {
        'tasks': tasks,
        'upcoming': upcoming,
        'specials': specials,
        'favorites': favorites,
        'priorities': priorities,
        'stats': stats,
    })

@login_required
def task_list(request):
    qs = Task.objects.filter(owner=request.user).order_by('-created')
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', 'all')
    priority = request.GET.get('priority', 'all')

    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if status == 'active':
        qs = qs.filter(completed=False)
    elif status == 'completed':
        qs = qs.filter(completed=True)
    elif status == 'overdue':
        qs = qs.filter(completed=False, due_date__lt=timezone.now())
    if priority in ['low', 'med', 'high']:
        qs = qs.filter(priority=priority)
    return render(request, 'tasks/task_list.html', {
        'tasks': qs,
        'query': q,
        'status': status,
        'priority': priority,
    })

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Add Task'})

@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Edit Task'})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save(update_fields=['completed'])
    return redirect(request.POST.get('next') or 'task_list')

@login_required
def weekly_calendar(request):
    today = timezone.localdate()
    start = today - timedelta(days=today.weekday())
    week_days = [start + timedelta(days=i) for i in range(7)]
    tasks = Task.objects.filter(owner=request.user, due_date__date__range=(week_days[0], week_days[-1])).order_by('due_date')
    schedule = []
    for d in week_days:
        schedule.append({
            'date': d,
            'is_today': d == today,
            'tasks': tasks.filter(due_date__date=d),
        })
    return render(request, 'tasks/calendar.html', {'schedule': schedule, 'week_start': start})

@login_required
def settings_view(request):
    user = request.user
    if request.method == 'POST':
        # handle multiple simple forms by name
        if 'special_add' in request.POST:
            form = SpecialDayForm(request.POST)
            if form.is_valid():
                sd = form.save(commit=False)
                sd.owner = user
                sd.save()
                return redirect('settings')
        if 'hobby_add' in request.POST:
            form = HobbyForm(request.POST)
            if form.is_valid():
                hb = form.save(commit=False)
                hb.owner = user
                hb.save()
                return redirect('settings')
        if 'fav_add' in request.POST:
            form = FavoritePersonForm(request.POST)
            if form.is_valid():
                fp = form.save(commit=False)
                fp.owner = user
                fp.save()
                return redirect('settings')
    specials = SpecialDay.objects.filter(owner=user)
    hobbies = Hobby.objects.filter(owner=user)
    favorites = FavoritePerson.objects.filter(owner=user)
    return render(request, 'settings.html', {'specials': specials, 'hobbies': hobbies, 'favorites': favorites,
                                             'special_form': SpecialDayForm(), 'hobby_form': HobbyForm(), 'fav_form': FavoritePersonForm()})

@login_required
def reminders_api(request):
    now = timezone.now()
    soon = now + timedelta(minutes=60)
    tasks = Task.objects.filter(owner=request.user, completed=False, reminder__isnull=False, reminder__lte=soon, reminder__gte=now)
    data = []
    for t in tasks:
        data.append({'id': t.id, 'title': t.title, 'reminder': t.reminder.isoformat()})
    return JsonResponse({'reminders': data})
