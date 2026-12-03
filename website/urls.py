from django.urls import path
from django.views.generic import RedirectView

from .views import page_view, contact_submit, service_inquiry_submit, service_detail_view

urlpatterns = [
    path('contact/submit/', contact_submit, name='contact_submit'),
    path('service-inquiry/submit/', service_inquiry_submit, name='service_inquiry_submit'),
    path('service/<int:pk>/', service_detail_view, name='service-detail'),
    path('services/<int:pk>/', service_detail_view, name='services-detail-alt'),
    path('', RedirectView.as_view(url='/index.html', permanent=False), name='home'),
    path('index.html', page_view, {'page_name': 'index'}, name='index'),
    path('about.html', page_view, {'page_name': 'about'}, name='about'),
    path('services.html', page_view, {'page_name': 'services'}, name='services'),
    path('product.html', page_view, {'page_name': 'product'}, name='product'),
    path('our-work.html', page_view, {'page_name': 'our-work'}, name='our-work'),
    path('case-studies.html', page_view, {'page_name': 'case-studies'}, name='case-studies'),

    path('careers.html', page_view, {'page_name': 'careers'}, name='careers'),

    path('contact.html', page_view, {'page_name': 'contact'}, name='contact'),
    path('website-development.html', page_view, {'page_name': 'website-development'}, name='website-development'),
    path('software-development.html', page_view, {'page_name': 'software-development'}, name='software-development'),
    path('digital-marketing.html', page_view, {'page_name': 'digital-marketing'}, name='digital-marketing'),
    path('graphics-design.html', page_view, {'page_name': 'graphics-design'}, name='graphics-design'),
    path('video-editing.html', page_view, {'page_name': 'video-editing'}, name='video-editing'),
    path('seo-optimization.html', page_view, {'page_name': 'seo-optimization'}, name='seo-optimization'),
]
