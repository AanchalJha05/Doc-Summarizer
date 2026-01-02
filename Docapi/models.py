from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
# Create your models here.
class Document(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    file= models.FileField(
        upload_to= 'document/', validators = [FileExtensionValidator(['pdf','docx','txt'])]
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    summary = models.TextField(blank = True, null=True)
    
    def __str__(self):
        return f"{self.user.username} uploaded {self.file.name} on {self.uploaded_at.strftime('%d-%m-%y')}"
