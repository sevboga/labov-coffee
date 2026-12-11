from django.db import models
from django.core.validators import MinLengthValidator

# incoming message from the contact page | validations (min, max characters and email check) are done here

class ContactMessage(models.Model):
    name = models.CharField(max_length=30, validators=[MinLengthValidator(3)])
    email = models.EmailField()
    subject = models.CharField(max_length=100, validators=[MinLengthValidator(3)])
    message = models.TextField(max_length=2000, validators=[MinLengthValidator(10)])
    # the date & time will be auto stored
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}: {self.subject}"

