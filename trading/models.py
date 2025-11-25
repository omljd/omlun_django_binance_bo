from django.db import models
from django.contrib.auth.models import User

class OrderLog(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)
    symbol = models.CharField(max_length=32)
    side = models.CharField(max_length=4)
    order_type = models.CharField(max_length=32)
    params = models.JSONField(default=dict)
    response = models.JSONField(default=dict)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.symbol} {self.side} {self.order_type} @ {self.created_at}"
