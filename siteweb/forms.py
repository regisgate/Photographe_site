from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Votre nom",
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Votre adresse email",
            }),
            "subject": forms.TextInput(attrs={
                "placeholder": "Sujet de votre demande",
            }),
            "message": forms.Textarea(attrs={
                "placeholder": "Parlez-moi de votre projet photo",
            }),
        }