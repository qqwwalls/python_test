from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import ContactForm
from .models import Contact


@require_http_methods(['GET'])
def contact_list(request):
    query = request.GET.get('q', '').strip()
    contacts = Contact.objects.all()
    total = contacts.count()
    if query:
        term = query.casefold()
        contacts = [contact for contact in contacts if term in contact.first_name.casefold() or term in contact.last_name.casefold()]
    return render(request, 'contacts/list.html', {'contacts': contacts, 'query': query, 'total': total})


@require_http_methods(['GET', 'POST'])
def contact_create(request):
    form = ContactForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        contact = form.save()
        messages.success(request, f'Контакт «{contact}» додано.')
        return redirect('contacts:list')
    return render(request, 'contacts/form.html', {'form': form, 'title': 'Новий контакт', 'button': 'Додати контакт'})


@require_http_methods(['GET', 'POST'])
def contact_update(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    form = ContactForm(request.POST if request.method == 'POST' else None, instance=contact)
    if request.method == 'POST' and form.is_valid():
        contact = form.save()
        messages.success(request, f'Контакт «{contact}» оновлено.')
        return redirect('contacts:list')
    return render(request, 'contacts/form.html', {'form': form, 'title': 'Редагувати контакт', 'button': 'Зберегти зміни'})


@require_http_methods(['GET', 'POST'])
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        name = str(contact)
        contact.delete()
        messages.success(request, f'Контакт «{name}» видалено.')
        return redirect('contacts:list')
    return render(request, 'contacts/confirm_delete.html', {'contact': contact})
