from django import forms

class TicketForm(forms.Form):
    message= forms.CharField(widget=forms.Textarea , required=True)
    name = forms.CharField(max_length= 50 , required=True)
    email = forms.EmailField(required=True)
    mobile = forms.CharField( max_length=11, required=True)
    subject = forms.CharField( max_length=250, required=True)
    