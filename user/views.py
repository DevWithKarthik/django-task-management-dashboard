from django.shortcuts import render
from admininfo.models import Tasks

# Create your views here.

def user_view(request):
    
    task_list = Tasks.objects.all()
    return render(request, 'user_info.html', {'task_list': task_list})