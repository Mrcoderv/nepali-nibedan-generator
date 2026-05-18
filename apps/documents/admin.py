from django.contrib import admin
from .models import Category, DocumentTemplate, TemplateField, DocumentSubmission

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon_name')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

class TemplateFieldInline(admin.TabularInline):
    model = TemplateField
    extra = 3
    ordering = ('order', 'id')
    fields = ('name', 'label', 'field_type', 'placeholder', 'required', 'choices_text', 'order')

@admin.register(DocumentTemplate)
class DocumentTemplateAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'created_at', 'updated_at')
    list_filter = ('category', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')
    inlines = [TemplateFieldInline]
    fieldsets = (
        (None, {
            'fields': ('category', 'title', 'slug', 'description', 'thumbnail', 'is_active')
        }),
        ('HTML Document Structure', {
            'classes': ('collapse',),
            'fields': ('body_template',),
            'description': 'Use HTML to format the document layout. You can place dynamic fields anywhere using standard double curly placeholders, e.g. {{ full_name }} or {{ date_of_birth }}.'
        }),
    )

@admin.register(DocumentSubmission)
class DocumentSubmissionAdmin(admin.ModelAdmin):
    list_display = ('template', 'user', 'created_at')
    list_filter = ('template', 'created_at')
    readonly_fields = ('template', 'user', 'filled_data', 'signature_file', 'generated_pdf', 'created_at')
    search_fields = ('user__username', 'template__title')
