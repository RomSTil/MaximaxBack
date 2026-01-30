from django.shortcuts import render
from django.utils import timezone
from django.db.models import F
from .models import PageCounter

def counter_page(request):
    counter_obj, created = PageCounter.objects.get_or_create(name="counter_page")

    PageCounter.objects.filter(pk=counter_obj.pk).update(count=F("count") + 1)

    counter_obj.refresh_from_db()

    current_time = timezone.localtime().strftime("%H:%M")

    return render(request, "pagecounter/counter.html", {
        "count": counter_obj.count,
        "time": current_time
    })
