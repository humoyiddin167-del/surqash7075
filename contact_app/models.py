from django.db import models

class Contact(models.Model):
    full_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=64)
    phone_number = models.CharField(max_length=9)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
    
