from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField("Имя", max_length=100)
    age = models.IntegerField("Возраст")
    city = models.CharField("Город", max_length=100)
    email = models.EmailField("Почта")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    # (verbose_name for the model itself is handled in Meta)

    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'