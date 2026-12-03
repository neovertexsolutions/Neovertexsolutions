from django.contrib import admin
from django.contrib.admin import AdminSite
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _
from .models import Service, ContactMessage, ServiceInquiry, TeamMember, Product, Work


# ─── Custom Admin Site with real dashboard stats ────────────────────────────

class MyCompanyAdminSite(AdminSite):
    site_header = "My Company Admin"
    site_title  = "My Company"
    index_title = "Dashboard"

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context.update({
            # Stat counts
            'services_count':          Service.objects.count(),
            'products_count':          Product.objects.count(),
            'works_count':             Work.objects.count(),
            'team_count':              TeamMember.objects.count(),
            'total_messages_count':    ContactMessage.objects.count(),
            'unread_messages_count':   ContactMessage.objects.filter(read=False).count(),
            'service_inquiries_count': ServiceInquiry.objects.count(),
            'unread_inquiries_count':  ServiceInquiry.objects.filter(read=False).count(),
            # Recent records
            'recent_services':         Service.objects.order_by('order')[:8],
            'recent_products':         Product.objects.order_by('-created_at')[:8],
            'recent_works':            Work.objects.order_by('-created_at')[:8],
            'recent_team':             TeamMember.objects.order_by('order')[:8],
            'recent_messages':         ContactMessage.objects.order_by('-created_at')[:8],
            'recent_inquiries':        ServiceInquiry.objects.order_by('-created_at')[:10],
        })
        return super().index(request, extra_context)


admin.site.__class__ = MyCompanyAdminSite


# ─── Model Admins ────────────────────────────────────────────────────────────

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'created_at')
    list_editable = ('order',)
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Service Information', {
            'fields': ('title', 'description', 'icon', 'image', 'features', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'read', 'created_at')
    list_filter = ('read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'name', 'email', 'subject', 'message')
    actions = ['mark_as_read', 'mark_as_unread']

    def mark_as_read(self, request, queryset):
        queryset.update(read=True)
        self.message_user(request, "Selected messages marked as read.")
    mark_as_read.short_description = "Mark selected as read"

    def mark_as_unread(self, request, queryset):
        queryset.update(read=False)
        self.message_user(request, "Selected messages marked as unread.")
    mark_as_unread.short_description = "Mark selected as unread"

    fieldsets = (
        ('Message Information', {
            'fields': ('name', 'email', 'subject', 'message', 'read')
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(ServiceInquiry)
class ServiceInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'service', 'short_message', 'read', 'created_at')
    list_filter = ('service', 'read', 'created_at')
    search_fields = ('name', 'email', 'phone', 'service', 'message')
    readonly_fields = ('name', 'email', 'phone', 'service', 'message', 'created_at')
    actions = ['mark_as_read', 'mark_as_unread']

    def short_message(self, obj):
        return (obj.message[:60] + '…') if len(obj.message) > 60 else obj.message
    short_message.short_description = "Project Details"

    def mark_as_read(self, request, queryset):
        queryset.update(read=True)
        self.message_user(request, "Selected service inquiries marked as read.")
    mark_as_read.short_description = "Mark selected as read"

    def mark_as_unread(self, request, queryset):
        queryset.update(read=False)
        self.message_user(request, "Selected service inquiries marked as unread.")
    mark_as_unread.short_description = "Mark selected as unread"

    fieldsets = (
        ('Service Request Details', {
            'fields': ('name', 'email', 'phone', 'service', 'message', 'read')
        }),
        ('Submitted At', {
            'fields': ('created_at',),
        }),
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'name', 'position', 'email', 'order')
    list_editable = ('order',)
    search_fields = ('name', 'position', 'email')
    readonly_fields = ('created_at', 'image_preview')
    fieldsets = (
        ('Team Member Information', {
            'fields': ('name', 'position', 'bio', 'image', 'image_preview', 'email', 'order')
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            try:
                url = obj.image_url
                if url:
                    return format_html('<img src="{}" style="width: 44px; height: 44px; object-fit: cover; border-radius: 50%; box-shadow: 0 2px 6px rgba(0,0,0,0.15);" />', url)
            except Exception:
                pass
        return mark_safe('<span style="color: #999;">No photo</span>')
    image_preview.short_description = "Photo"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Product Information', {
            'fields': ('title', 'description', 'image', 'link')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    change_list_template = "admin/website/work/change_list.html"
    list_display = ('title', 'category', 'client', 'created_at', 'updated_at')
    list_filter = ('category',)
    search_fields = ('title', 'description', 'client')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Work/Portfolio Information', {
            'fields': ('title', 'category', 'description', 'image', 'link', 'client')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        category = request.GET.get('category')
        if category:
            qs = qs.filter(category=category)
        return qs
