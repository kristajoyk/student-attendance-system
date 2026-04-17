from django.shortcuts import render
from guests.models import Guest
from payments.models import Payment
from rooms.models import Room

def reports(request):
    total_guests = Guest.objects.count()
    total_payments = Payment.objects.count()
    total_rooms = Room.objects.count()
    occupied_rooms = Room.objects.filter(room_status='Occupied').count()
    unoccupied_rooms = Room.objects.filter(room_status='Not Occupied').count()

    from django.db.models import Sum
    total_revenue = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'total_guests': total_guests,
        'total_payments': total_payments,
        'total_rooms': total_rooms,
        'occupied_rooms': occupied_rooms,
        'unoccupied_rooms': unoccupied_rooms,
        'total_revenue': total_revenue,
    }
    return render(request, 'reports/reports.html', context)

# Create your views here.
