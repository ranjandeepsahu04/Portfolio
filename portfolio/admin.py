from django.contrib import admin
from django.utils.html import format_html
from .models import Skill, SkillCategory, Project, ProjectImage, Certificate, Achievement, About, ContactMessage

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    inlines = [SkillInline]

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    search_fields = ['name']

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 3

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'featured', 'created_at', 'image_preview']
    list_filter = ['status', 'featured']
    search_fields = ['title', 'technologies']
    prepopulated_fields = {'slug': ['title']}
    inlines = [ProjectImageInline]
    
    def image_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.cover_image.url)
        return "No Image"
    image_preview.short_description = 'Preview'

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['title', 'issuer', 'date_obtained', 'featured', 'image_preview']
    list_filter = ['featured', 'issuer']
    search_fields = ['title', 'issuer']
    
    def image_preview(self, obj):
        if obj.certificate_image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.certificate_image.url)
        return "No Image"
    image_preview.short_description = 'Preview'



@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'year', 'featured']
    list_filter = ['featured']

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'updated_at']
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'title', 'profile_image', 'bio', 'philosophy', 'unique_facts')
        }),
        ('Contact', {
            'fields': ('email', 'phone', 'location', 'resume_file')
        }),
        ('Social Media', {
            'fields': ('github', 'linkedin')
        }),
    )

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):  # Fixed: ModelansAdmin -> ModelAdmin
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']