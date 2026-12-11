import re
from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    bio = models.TextField()
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    email = models.EmailField()
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    cv = models.CharField(max_length=500, blank=True, null=True, help_text="Cloudinary URL")
    whatsapp = models.CharField(
        max_length=20,
        blank=True,
        help_text="e.g. 01XXXXXXXXX or +8801XXXXXXXXX"
    )

    def __str__(self):
        return self.name

    @property
    def whatsapp_link(self):
        """Builds a wa.me link from whatever format the number was typed in."""
        digits = ''.join(ch for ch in (self.whatsapp or '') if ch.isdigit())
        if digits.startswith('01') and len(digits) == 11:
            digits = '88' + digits  # Bangladeshi local number -> add country code
        return f'https://wa.me/{digits}' if digits else ''


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True, help_text="Main Thumbnail Image")
    tech_used = models.CharField(max_length=200, help_text="Comma separated, e.g. Django, Python, Bootstrap")
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# 🔹 নতুন যুক্ত করা মডেল: একাধিক ছবি/ভিডিও আপলোড করার জন্য
class ProjectMedia(models.Model):
    MEDIA_TYPE_CHOICES = (
        ('image', 'Image'),
        ('video', 'Video'),
        ('youtube', 'YouTube Link'),
        ('external', 'External URL'),
    )

    project = models.ForeignKey(
        Project,
        related_name='media_files',
        on_delete=models.CASCADE
    )
    file = models.ImageField(
        upload_to='project_media/',
        blank=True,
        null=True,
        help_text="ছবি বা ভিডিও আপলোড করো"
    )
    external_url = models.URLField(
        blank=True,
        null=True,
        help_text="YouTube/Vimeo/External URL দাও"
    )
    media_type = models.CharField(
        max_length=20,
        choices=MEDIA_TYPE_CHOICES,
        default='image'
    )
    caption = models.CharField(max_length=250, blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.project.title} - {self.media_type}"

    def get_youtube_id(self):
        """Pulls the 11-character video id out of any common YouTube link."""
        if self.media_type != 'youtube' or not self.external_url:
            return None
        match = re.search(
            r'(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([A-Za-z0-9_-]{11})',
            self.external_url,
        )
        return match.group(1) if match else None

    def get_youtube_embed(self):
        video_id = self.get_youtube_id()
        return f"https://www.youtube.com/embed/{video_id}" if video_id else None

    def get_youtube_thumbnail(self):
        video_id = self.get_youtube_id()
        return f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg" if video_id else None


class Skill(models.Model):
    name = models.CharField(max_length=100)
    icon_class = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="খালি রাখলে Name অনুযায়ী অটো আইকন সেট হবে।"
    )

    CATEGORY_CHOICES = [
        ('language', 'Language'),
        ('framework', 'Framework'),
        ('database', 'Database'),
        ('tool', 'Tool'),
        ('other', 'Other'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        return self.name

    @property
    def get_icon_class(self):
        if self.icon_class:
            return self.icon_class

        name_lower = self.name.lower().strip()

        mapping = {
            'django': 'devicon-django-plain colored',
            'css': 'devicon-css3-plain colored',
            'html': 'devicon-html5-plain colored',
            'python': 'devicon-python-plain colored',
            'sql': 'devicon-sqldeveloper-plain colored',
            'celery / redis': 'devicon-redis-plain colored',
            'redis': 'devicon-redis-plain colored',
            'cloudinary': 'devicon-canva-original colored',
            'git & github': 'devicon-github-original colored',
            'git': 'devicon-git-plain colored',
            'github': 'devicon-github-original colored',
            'gunicorn': 'devicon-python-plain colored',
            'postgresql': 'devicon-postgresql-plain colored',
            'render': 'devicon-express-original colored',
            'sqlite': 'devicon-sqlite-plain colored',
            'whitenoise': 'devicon-django-plain colored',
            'database design': 'devicon-postgresql-plain colored',
            'graphic design (freelancing)': 'devicon-figma-plain colored',
        }

        return mapping.get(name_lower, f"devicon-{name_lower.replace(' ', '')}-plain colored")


class Experience(models.Model):
    role = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    start_date = models.CharField(max_length=50, help_text="e.g. Jan 2024")
    end_date = models.CharField(max_length=50, help_text="e.g. Present", blank=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0, help_text="Lower number shows first")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.role} at {self.organization}"


class Education(models.Model):
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    year = models.CharField(max_length=50)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Certificate(models.Model):
    title = models.CharField(max_length=200, help_text="e.g. Web Application Development with Python")
    issuer = models.CharField(max_length=150, help_text="e.g. NSDA")
    level = models.CharField(max_length=50, blank=True, help_text="e.g. Level-4, 360 hours")
    year = models.CharField(max_length=50, blank=True)
    certificate_file = models.CharField(max_length=500, blank=True, null=True, help_text="Cloudinary URL")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.email}"


class Analytics(models.Model):
    projects_built = models.PositiveIntegerField(default=0)
    apis_designed = models.PositiveIntegerField(default=0)
    uptime_percentage = models.FloatField(default=99.9)
    git_commits = models.PositiveIntegerField(default=0)
    cv_downloads = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "Analytics"

    def __str__(self):
        return "Portfolio Analytics Stats"


class VisitorLog(models.Model):
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    page_visited = models.CharField(max_length=200, default='/')
    visited_at = models.DateTimeField(auto_now_add=True)
    country = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['-visited_at']

    def __str__(self):
        return f"{self.ip_address} - {self.visited_at.strftime('%Y-%m-%d %H:%M')}"