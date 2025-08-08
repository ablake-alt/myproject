from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import UserName

# Create your views here.
def home(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        if name:
            UserName.objects.create(name=name)
            messages.success(request, f'Hello, {name}!')
            return redirect('home')
        
        names = UserName.objects.all()
        return render(request, 'home.html', {'names': name})
    