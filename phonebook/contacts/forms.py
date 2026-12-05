import re

from django import forms

from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'email', 'phone', 'notes']
        widgets = {
            'phone': forms.TextInput(attrs={'type': 'tel', 'placeholder': '+380 50 123 45 67'}),
            'notes': forms.Textarea(attrs={'rows': 4}),
        }
        error_messages = {
            'first_name': {'required': 'Введіть ім’я контакту.'},
            'last_name': {'required': 'Введіть прізвище контакту.'},
            'email': {'required': 'Введіть email.', 'invalid': 'Введіть коректний email.'},
            'phone': {'required': 'Введіть контактний телефон.'},
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        digits = re.sub(r'\D', '', phone)
        if not re.fullmatch(r'\+?[0-9 ()-]+', phone) or not 7 <= len(digits) <= 15:
            raise forms.ValidationError('Телефон має містити від 7 до 15 цифр. Дозволені +, пробіли, дужки та дефіс.')
        return phone
