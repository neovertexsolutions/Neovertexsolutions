from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, blank=True, help_text="CSS class for icon")
    image = models.CharField(max_length=500, blank=True, help_text="Image URL or static path")
    features = models.TextField(blank=True, help_text="Key features / deliverables (one per line)")
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name_plural = "Services"

    def __str__(self):
        return self.title

    def get_detail_url(self):
        t = self.title.lower()
        if 'video' in t:
            return '/video-editing.html'
        elif 'software' in t:
            return '/software-development.html'
        elif 'web' in t:
            return '/website-development.html'
        elif 'marketing' in t:
            return '/digital-marketing.html'
        elif 'graphic' in t or 'design' in t:
            return '/graphics-design.html'
        elif 'seo' in t or 'search' in t:
            return '/seo-optimization.html'
        return f'/service/{self.id}/'

    def get_features_list(self):
        if not self.features:
            return []
        return [f.strip() for f in self.features.splitlines() if f.strip()]


class CaseStudy(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=500, blank=True)
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Case Studies"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class BlogPost(models.Model):
    CATEGORY_CHOICES = [
        ('technology',  'Technology'),
        ('design',      'Design'),
        ('marketing',   'Marketing'),
        ('business',    'Business'),
        ('seo',         'SEO'),
        ('ai',          'AI & Innovation'),
        ('other',       'Other'),
    ]

    title       = models.CharField(max_length=200)
    excerpt     = models.TextField(blank=True, help_text="Short summary shown on blog listing page")
    content     = models.TextField()
    author      = models.CharField(max_length=100)
    image       = models.CharField(max_length=500, blank=True, help_text="Cover image URL")
    category    = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='technology')
    read_time   = models.PositiveIntegerField(default=5, help_text="Estimated read time in minutes")
    published   = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_excerpt(self):
        if self.excerpt:
            return self.excerpt
        words = self.content.split()
        return ' '.join(words[:30]) + ('…' if len(words) > 30 else '')


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class ServiceInquiry(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    service = models.CharField(max_length=200)
    message = models.TextField()
    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Service Inquiry"
        verbose_name_plural = "Service Inquiries"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.service}"


class TeamMember(models.Model):
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='team/', blank=True, null=True, help_text="Upload team member photo")
    email = models.EmailField(blank=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.name} - {self.position}"

    @property
    def image_url(self):
        if self.image:
            raw = str(self.image)
            if raw.startswith('/static/') or raw.startswith('/media/') or raw.startswith('http://') or raw.startswith('https://'):
                return raw
            try:
                return self.image.url
            except Exception:
                return raw
        return ""


class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=500, blank=True)
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Work(models.Model):
    CATEGORY_CHOICES = [
        ('website',   'Website'),
        ('web_app',   'Web App'),
        ('desktop',   'Desktop Software'),
        ('mobile',    'Mobile App'),
        ('branding',  'Branding / Design'),
        ('marketing', 'Digital Marketing'),
        ('video',     'Video Editing'),
        ('other',     'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=500, blank=True)
    link = models.URLField(blank=True)
    client = models.CharField(max_length=200, blank=True)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='website',
        help_text='Type / category of this project'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Our Work"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_category_display_badge(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)
