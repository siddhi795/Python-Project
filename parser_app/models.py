from django.db import models

# Create your models here.
class Candidate(models.Model):
    name = models.CharField(max_length=200,blank=True,null=True)
    email = models.EmailField(blank=True,null=True)
    phone = models.CharField(max_length=20,blank=True,null=True)
    skills = models.TextField(blank=True,null=True)
    experience = models.TextField(blank=True,null=True)
    education = models.TextField(blank=True,null=True)
    resume_file = models.FileField(upload_to='resumes/',blank=True,null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name if self.name else "Unnamed Candidate"
