from django.db import models
from django.urls import reverse

class Task(models.Model):
    STATUS_CHOICES = [
        ('новая', 'Новая'),
        ('в процессе', 'В процессе'),
        ('завершена', 'Завершена'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    description = models.TextField(blank=True, verbose_name='Описание')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='новая', verbose_name='Статус')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('task_list')
    
    @classmethod
    def get_new_tasks(cls):
        """Получить все новые задачи"""
        return cls.objects.filter(status='новая')
    
    @classmethod
    def get_in_progress_tasks(cls):
        """Получить задачи в процессе"""
        return cls.objects.filter(status='в процессе')
    
    @classmethod
    def get_completed_tasks(cls):
        """Получить завершенные задачи"""
        return cls.objects.filter(status='завершена')
    
    def is_new(self):
        """Проверить, является ли задача новой"""
        return self.status == 'новая'
    
    def is_in_progress(self):
        """Проверить, находится ли задача в процессе"""
        return self.status == 'в процессе'
    
    def is_completed(self):
        """Проверить, завершена ли задача"""
        return self.status == 'завершена'