from django.shortcuts import render
from .models import Ticket
from .forms import TicketForm


def ticket(request):
    ticket_obj = Ticket.objects.create()
   
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            ticket_obj.message = cd["message"]
            ticket_obj.name = cd["name"]
            ticket_obj.email = cd["email"]
            ticket_obj.subject = cd["subject"]
            ticket_obj.mobile = cd["mobile"]
            ticket_obj.save()

    else : 
        form = TicketForm()
    return render(request, 'ticket/ticket.html', {"form": form})