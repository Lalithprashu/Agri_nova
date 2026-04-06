from django.db import models

class Fertilizer(models.Model):
    name = models.CharField(max_length=100)
    image = models.URLField(blank=True, null=True)  # Using URLField for simplicity
    description = models.TextField()
    suitable_crops = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Fertilizer"
        verbose_name_plural = "Fertilizers"