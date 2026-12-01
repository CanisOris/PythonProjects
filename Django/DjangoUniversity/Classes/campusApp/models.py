from django.db import models
# class object
class UniversityCampus(models.Model):
    name = models.CharField(max_length=100)
    state = models.CharField(max_length=2)
    campusId = models.IntegerField()


# allows name to be set instead of auto
class Meta:
    verbose_name = 'University Campus'