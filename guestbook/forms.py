from django import forms
from .models import GuestbookEntry

class GuestbookEntryForm(forms.ModelForm):
    class Meta:
        model = GuestbookEntry
        fields = ["name", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Имя"}),
            "message": forms.Textarea(attrs={"placeholder": "Ваше сообщение", "rows": 4}),
        }

    def clean_message(self):
        msg = (self.cleaned_data.get("message") or "").strip()
        if not msg:
            raise forms.ValidationError("Сообщение не должно быть пустым.")
        return msg

    def clean_name(self):
        # можно просто обрезать пробелы
        return (self.cleaned_data.get("name") or "").strip()
