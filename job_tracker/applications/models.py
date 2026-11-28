from django.db import models

# Create your models here.
class JobApplication(models.Model):
    comapny_name =models.CharField(max_length=100)

    job_role=models.CharField(max_length=100)
    expected_salary = models.IntegerField()
    description =models.TextField()
    expected_salary = models.IntegerField()
    is_active = models.BooleanField(default=True)
    applied_date =models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
class Application(models.Model):

    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('interview', 'Interview'),
        ('selected', 'Selected'),
        ('rejected', 'Rejected'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='applied'
    )
    