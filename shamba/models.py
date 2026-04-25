from django.db import models

# Create your models here.
class Field(models.Model):
    STATUS= {
        ('active', 'active'),
        ('risk', 'risk'),
        ('completed', 'completed')
    }

    STAGE= {
        ('planted', 'planted'),
        ('growing', 'growing'),
        ('ready', 'ready'),
        ('harvest', 'harvest')
    }
    
    # ref = models.CharField(max_length=100, blank=True, unique=True, default=uuid.uuid4)
    name = models.CharField(max_length=100, null=True)
    type = models.CharField(max_length=100, null=True)
    status = models.CharField(max_length=100, null=True, choices=STATUS)
    stage= models.CharField(max_length=100, null=True, choices=STAGE)
    date = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name if self.name else ''