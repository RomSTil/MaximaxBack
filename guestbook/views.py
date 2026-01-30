from django.shortcuts import render, redirect
from .models import GuestbookEntry
from .forms import GuestbookEntryForm

def guestbook_page(request):
    if request.method == "POST":
        form = GuestbookEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.name = entry.name.strip() or "Анонимно"
            entry.save()
            return redirect("guestbook:home")
    else:
        form = GuestbookEntryForm()

    entries = GuestbookEntry.objects.all()
    return render(request, "guestbook/guestbook.html", {"entries": entries, "form": form})
