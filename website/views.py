from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Service, CaseStudy, BlogPost, TeamMember, Product, Work, ContactMessage, ServiceInquiry


def page_view(request, page_name):
    context = {}

    if page_name == 'index':
        context['services'] = Service.objects.all().order_by('order')
        context['products'] = Product.objects.all()
        context['works'] = Work.objects.all()[:6]
        context['team'] = TeamMember.objects.all()[:4]

    elif page_name == 'services':
        context['services'] = Service.objects.all().order_by('order')

    elif page_name == 'product':
        context['products'] = Product.objects.all()

    elif page_name == 'our-work':
        context['works'] = Work.objects.all()

    elif page_name == 'case-studies':
        context['case_studies'] = CaseStudy.objects.all()

    elif page_name == 'blog':
        context['blogs'] = BlogPost.objects.filter(published=True).order_by('-created_at')

    elif page_name == 'about':
        context['team'] = TeamMember.objects.all()

    return render(request, f'{page_name}.html', context)


def service_detail_view(request, pk):
    """Dynamic service details page for any service."""
    service = get_object_or_404(Service, pk=pk)
    # If the service title matches one of the specialized templates, we can redirect or render directly
    return render(request, 'service-detail.html', {'service': service})


@require_POST
def contact_submit(request):
    """Handle contact form submission and save to database."""
    try:
        fname   = request.POST.get('fname', '').strip()
        lname   = request.POST.get('lname', '').strip()
        email   = request.POST.get('email', '').strip()
        phone   = request.POST.get('phone', '').strip()
        service = request.POST.get('service', '').strip()
        message = request.POST.get('message', '').strip()

        # Validate required fields
        if not fname or not email or not message:
            return JsonResponse({'success': False, 'error': 'Please fill all required fields.'})

        full_name = f"{fname} {lname}".strip()
        subject   = service if service else 'General Enquiry'
        # Append phone to message for reference
        full_message = message
        if phone:
            full_message = f"Phone: {phone}\n\n{message}"

        ContactMessage.objects.create(
            name    = full_name,
            email   = email,
            subject = subject,
            message = full_message,
            read    = False,
        )
        return JsonResponse({'success': True})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


@require_POST
def service_inquiry_submit(request):
    """Handle service section form submission and save to ServiceInquiry."""
    try:
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        service = request.POST.get('service', '').strip()
        message = request.POST.get('message', '').strip()

        if not name or not email or not phone or not service or not message:
            return JsonResponse({'success': False, 'error': 'Please fill in all required fields.'})

        ServiceInquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            service=service,
            message=message,
            read=False,
        )
        return JsonResponse({'success': True})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})




@staff_member_required
def admin_dashboard(request):
    """Custom admin dashboard with real website stats."""
    context = {
        # Stats counts
        'services_count':       Service.objects.count(),
        'products_count':       Product.objects.count(),
        'works_count':          Work.objects.count(),
        'team_count':           TeamMember.objects.count(),
        'blogs_count':          BlogPost.objects.count(),
        'case_studies_count':   CaseStudy.objects.count(),
        'total_messages_count': ContactMessage.objects.count(),
        'unread_messages_count':ContactMessage.objects.filter(read=False).count(),
        'service_inquiries_count': ServiceInquiry.objects.count(),
        'unread_inquiries_count':  ServiceInquiry.objects.filter(read=False).count(),

        # Recent records
        'recent_services':      Service.objects.order_by('order')[:8],
        'recent_products':      Product.objects.order_by('-created_at')[:8],
        'recent_works':         Work.objects.order_by('-created_at')[:8],
        'recent_team':          TeamMember.objects.order_by('order')[:8],
        'recent_messages':      ContactMessage.objects.order_by('-created_at')[:8],
        'recent_inquiries':     ServiceInquiry.objects.order_by('-created_at')[:10],
        'recent_blogs':         BlogPost.objects.order_by('-created_at')[:6],
    }
    return render(request, 'admin/index.html', context)

