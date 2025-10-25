from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from ckeditor.fields import RichTextField  # <-- 1. ДОБАВЬТЕ ЭТОТ ИМПОРТ


class Service(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название услуги")
    short_description = models.TextField(verbose_name="Краткое описание (для карточки)", blank=True)

    detailed_description = RichTextField(verbose_name="Полное описание (для страницы услуги)", blank=True)

    icon_class = models.CharField(max_length=50, blank=True, verbose_name="Класс иконки")
    slug = models.SlugField(max_length=200, unique=True, blank=True, verbose_name="URL (слаг)")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('service_detail', kwargs={'service_slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ['id']


# ... (Модель Testimonial остается без изменений) ...
class Testimonial(models.Model):
    client_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    company_name = models.CharField(max_length=100, blank=True, verbose_name="Название компании")
    text = models.TextField(verbose_name="Текст отзыва")
    date_added = models.DateField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return f"Отзыв от {self.client_name} ({self.company_name})"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ['-date_added']