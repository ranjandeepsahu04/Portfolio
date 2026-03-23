from django.db import models
from django.core.validators import MinLengthValidator, MaxValueValidator, MinValueValidator
from django.utils import timezone

# Create your models here.

class SkillCategory(models.Model):
    """Category for skills (e.g., Frontend, Backend, Tools)"""
    name = models.CharField(max_length=100)
    icon_class = models.CharField(max_length=50, blank=True, default='fas fa-wrench', help_text="Font Awesome icon class for the category header (e.g., 'fas fa-wrench')")
    order = models.IntegerField(default=0, help_text="Display order (lower numbers first)")
    
    class Meta:
        verbose_name_plural = "Skill Categories"
        ordering = ['order']
    
    def __str__(self):
        return self.name

class Skill(models.Model):
    """Individual skills with proficiency"""
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Skill level from 0 to 100"
    )
    icon_class = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class (e.g., 'fa-python')")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.name} - {self.proficiency}%"

class Project(models.Model):
    """Project portfolio items"""
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('in_progress', 'In Progress'),
        ('planned', 'Planned'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    role = models.CharField(max_length=200, blank=True, help_text="Your role in the project")
    
    # Problem and Solution
    problem_statement = models.TextField(blank=True, help_text="What problem did this solve?")
    solution = models.TextField(blank=True, help_text="How did you solve it?")
    
    # Media
    cover_image = models.ImageField(upload_to='projects/', help_text="Main project image")
    
    # Project links
    technologies = models.CharField(max_length=500, help_text="Comma-separated list (e.g., Python, Django, React)")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    
    # Results
    results = models.TextField(blank=True, help_text="What were the outcomes?")
    challenges = models.TextField(blank=True, help_text="Challenges overcome")
    
    # Metadata
    featured = models.BooleanField(default=False, help_text="Show on homepage?")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-featured', '-created_at']
    
    def __str__(self):
        return self.title
    
    def technologies_list(self):
        """Return technologies as a list"""
        return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]
    
    def save(self, *args, **kwargs):
        """Auto-generate slug if not provided"""
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

class ProjectImage(models.Model):
    """Additional images for a project"""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"Image for {self.project.title}"

class Certificate(models.Model):
    """Certificates and achievements"""
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    date_obtained = models.DateField()
    description = models.TextField(blank=True)
    certificate_image = models.ImageField(upload_to='certificates/', blank=True, null=True)
    credential_id = models.CharField(max_length=100, blank=True)
    credential_url = models.URLField(blank=True, help_text="Link to verify certificate")
    featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-featured', 'order', '-date_obtained']
    
    def __str__(self):
        return f"{self.title} - {self.issuer} ({self.date_obtained.year})"



class Achievement(models.Model):
    """Awards, publications, and notable achievements"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_class = models.CharField(max_length=50, default='fa-trophy', 
                                  help_text="Font Awesome icon class")
    year = models.IntegerField()
    featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-year', '-featured']
    
    def __str__(self):
        return f"{self.title} ({self.year})"

class About(models.Model):
    """About Me section content"""
    name = models.CharField(max_length=100, default="Your Name")
    title = models.CharField(max_length=200, default="Developer & Designer")
    profile_image = models.ImageField(upload_to='about/')
    bio = models.TextField(help_text="Your story and background")
    philosophy = models.TextField(blank=True, help_text="Your approach to work")
    unique_facts = models.TextField(blank=True, help_text="What makes you unique")
    email = models.EmailField(default="sdeepranjan13@gmail.com")
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, blank=True)
    resume_file = models.FileField(upload_to='resume/', blank=True, null=True)
    
    # Social media links - ONLY GITHUB AND LINKEDIN
    github = models.URLField(blank=True, default="https://github.com/ranjandeepsahu04", help_text="Your GitHub profile URL")
    linkedin = models.URLField(blank=True, default="https://www.linkedin.com/in/ranjandeepsahu04/", help_text="Your LinkedIn profile URL")
    
    # Meta
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "About"
    
    def __str__(self):
        return f"About {self.name}"
    
    def save(self, *args, **kwargs):
        """Ensure only one About instance exists"""
        if not self.pk and About.objects.exists():
            existing = About.objects.first()
            self.pk = existing.pk
        super().save(*args, **kwargs)

class ContactMessage(models.Model):
    """Messages from contact form"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject} ({self.created_at.date()})"