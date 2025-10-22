from django.contrib import admin
from .models import Service, Testimonial # Убрали Project и TeamMember

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_class', 'slug')
    # Эта строка АВТОМАТИЧЕСКИ ЗАПОЛНИТ поле SLUG
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'company_name', 'date_added')