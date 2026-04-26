
from django.db import models

from django.conf import settings


class Task(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    status = models.ForeignKey('TaskStatus', on_delete=models.PROTECT)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    class Meta:
        ordering = ['-created_at']


class TaskStatus(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    position = models.PositiveIntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.position is None:
            last_position = TaskStatus.objects.filter(user=self.user).aggregate(models.Max('position')).get('position__max')
            #filtra por usuário, agregate para pegar o valor máximo, esse valor vem em dicionário, get para extrair a chave,
            #caso não encontre nada retorna none
            self.position = (last_position or 0) + 1

        super().save(*args, **kwargs)

    class Meta:
        ordering = ['position']
        unique_together = ('user', 'name')
