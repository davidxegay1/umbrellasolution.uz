from django.shortcuts import render, get_object_or_404
from .models import Service, Testimonial  # Убрали Project и TeamMember


def index(request):
    services = Service.objects.all()
    testimonials = Testimonial.objects.all()

    context = {
        'services': services,
        'testimonials': testimonials,
    }
    return render(request, 'index.html', context)


def service_detail(request, service_slug):
    service = get_object_or_404(Service, slug=service_slug)

    context = {
        'service': service,
    }
    return render(request, 'service_detail.html', context)