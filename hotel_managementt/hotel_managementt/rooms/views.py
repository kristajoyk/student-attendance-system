from django.shortcuts import render, redirect
from .models import Room
from .forms import RoomForm

def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'rooms/room_list.html', {'rooms': rooms})

def add_room(request):
    form = RoomForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('room_list')

    return render(request, 'rooms/rooms.html', {'form': form})
# Create your views here.
