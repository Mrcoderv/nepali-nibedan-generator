from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Category Name")
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    icon_name = models.CharField(max_length=50, default="file-text", help_text="Lucide or FontAwesome icon name (e.g. briefcase, home, award)")
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class DocumentTemplate(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='templates')
    title = models.CharField(max_length=200, verbose_name="Document Title")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(verbose_name="Description")
    body_template = models.TextField(help_text="HTML template with double curly placeholders, e.g. {{ full_name }} or {{ application_date }}.")
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class TemplateField(models.Model):
    FIELD_TYPES = (
        ('text', 'Short Text (एक हरफ पाठ)'),
        ('textarea', 'Long Text (लामो पाठ)'),
        ('date', 'Date (मिति)'),
        ('select', 'Dropdown Select (छनोट सूची)'),
        ('radio', 'Radio Button (विकल्प बटन)'),
        ('checkbox', 'Checkbox (हो/होइन)'),
        ('file', 'File Upload (फाइल अपलोड)'),
        ('signature', 'Signature Upload (हस्ताक्षर अपलोड)'),
    )
    template = models.ForeignKey(DocumentTemplate, on_delete=models.CASCADE, related_name='fields')
    name = models.CharField(max_length=50, help_text="Placeholder name in template (e.g. full_name, leave_days). Use only letters, numbers, and underscores.")
    label = models.CharField(max_length=150, help_text="Nepali/English label displayed on the form (e.g. कर्मचारीको पूरा नाम)")
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES, default='text')
    placeholder = models.CharField(max_length=200, blank=True, null=True, help_text="Sample placeholder text")
    required = models.BooleanField(default=True)
    choices_text = models.TextField(blank=True, null=True, help_text="For Dropdown/Radio fields. Enter choices separated by commas (e.g., आकस्मिक बिदा, घर बिदा).")
    order = models.IntegerField(default=0, help_text="Ordering of the fields in the form.")

    class Meta:
        ordering = ['order', 'id']
        unique_together = ('template', 'name')

    def __str__(self):
        return f"{self.template.title} - {self.label} ({self.name})"

    def get_choices(self):
        if self.choices_text:
            return [choice.strip() for choice in self.choices_text.split(',') if choice.strip()]
        return []

class DocumentSubmission(models.Model):
    template = models.ForeignKey(DocumentTemplate, on_delete=models.SET_NULL, blank=True, null=True, related_name='submissions')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True, related_name='submissions')
    filled_data = models.JSONField(default=dict, help_text="Stores user input for the template fields.")
    signature_file = models.ImageField(upload_to='signatures/', blank=True, null=True)
    generated_pdf = models.FileField(upload_to='generated_pdfs/', blank=True, null=True)
    custom_title = models.CharField(max_length=200, blank=True, null=True, verbose_name="Custom Title")
    custom_body = models.TextField(blank=True, null=True, verbose_name="Custom Body HTML")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        user_str = self.user.username if self.user else "Anonymous"
        title = self.template.title if self.template else (self.custom_title or "Custom Document")
        return f"Submission - {title} by {user_str} on {self.created_at.strftime('%Y-%m-%d %H:%M')}"
