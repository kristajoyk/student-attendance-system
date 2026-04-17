from django.shortcuts import render, redirect
from .models import Guest
from .forms import GuestForm

def guest_list(request):
    guests = Guest.objects.all()
    return render(request, 'guests/guest_list.html', {'guests': guests})

def add_guest(request):
    form = GuestForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect ('guest_list')
    return render(request, 'guests/guests.html', {'form': form})

# Create your views here.
