from django.db import models

class GuestbookEntry(models.Model):
    name = models.CharField(max_length=60, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def display_name(self) -> str:
        return self.name.strip() or "Анонимно"

    def __str__(self):
        return f"{self.display_name()}: {self.created_at:%Y-%m-%d %H:%M}"
