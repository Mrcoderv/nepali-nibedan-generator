from django import forms
from .models import TemplateField, DocumentTemplate

class DynamicDocumentForm(forms.Form):
    def __init__(self, *args, **kwargs):
        # Pop the template instance out of kwargs
        self.template = kwargs.pop('template', None)
        super().__init__(*args, **kwargs)

        if not self.template:
            return

        # Fetch all fields related to this template, ordered appropriately
        fields_queryset = self.template.fields.all()

        for field in fields_queryset:
            form_field = None
            widget_attrs = {
                'id': f'field_{field.name}',
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-emerald-500/20 focus:border-emerald-500 transition-all duration-200 outline-none bg-gray-50/50 hover:bg-white focus:bg-white',
                'placeholder': field.placeholder or '',
            }

            if field.field_type == 'text':
                form_field = forms.CharField(
                    label=field.label,
                    required=field.required,
                    max_length=200,
                    widget=forms.TextInput(attrs=widget_attrs)
                )
            elif field.field_type == 'textarea':
                widget_attrs['rows'] = 4
                form_field = forms.CharField(
                    label=field.label,
                    required=field.required,
                    widget=forms.Textarea(attrs=widget_attrs)
                )
            elif field.field_type == 'date':
                widget_attrs['class'] += ' nepali-datepicker'
                widget_attrs['autocomplete'] = 'off'
                form_field = forms.CharField(
                    label=field.label,
                    required=field.required,
                    widget=forms.TextInput(attrs=widget_attrs)
                )
            elif field.field_type == 'select':
                choices = [(choice, choice) for choice in field.get_choices()]
                # Add an empty option if not strictly required
                choices = [('', '--- छनौट गर्नुहोस् (Select) ---')] + choices
                form_field = forms.ChoiceField(
                    label=field.label,
                    required=field.required,
                    choices=choices,
                    widget=forms.Select(attrs=widget_attrs)
                )
            elif field.field_type == 'radio':
                choices = [(choice, choice) for choice in field.get_choices()]
                widget_attrs_radio = {
                    'class': 'h-5 w-5 text-emerald-600 focus:ring-emerald-500 border-gray-300 transition duration-150 ease-in-out'
                }
                form_field = forms.ChoiceField(
                    label=field.label,
                    required=field.required,
                    choices=choices,
                    widget=forms.RadioSelect(attrs=widget_attrs_radio)
                )
            elif field.field_type == 'checkbox':
                widget_attrs_cb = {
                    'class': 'h-5 w-5 text-emerald-600 focus:ring-emerald-500 border-gray-300 rounded transition duration-150 ease-in-out cursor-pointer'
                }
                form_field = forms.BooleanField(
                    label=field.label,
                    required=False,
                    widget=forms.CheckboxInput(attrs=widget_attrs_cb)
                )
            elif field.field_type == 'file':
                # Custom file upload styling
                widget_attrs['class'] = 'w-full text-sm text-gray-500 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-sm file:font-semibold file:bg-emerald-50 file:text-emerald-700 hover:file:bg-emerald-100 transition-all cursor-pointer border border-dashed border-gray-300 p-2 bg-white'
                form_field = forms.FileField(
                    label=field.label,
                    required=field.required,
                    widget=forms.ClearableFileInput(attrs=widget_attrs)
                )
            elif field.field_type == 'signature':
                # Custom signature file upload styling
                widget_attrs['class'] = 'w-full text-sm text-gray-500 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-sm file:font-semibold file:bg-emerald-50 file:text-emerald-700 hover:file:bg-emerald-100 transition-all cursor-pointer border border-dashed border-gray-300 p-2 bg-white'
                widget_attrs['accept'] = 'image/*'
                form_field = forms.ImageField(
                    label=field.label,
                    required=field.required,
                    widget=forms.ClearableFileInput(attrs=widget_attrs)
                )

            if form_field:
                # Add dynamic help text if present
                if hasattr(field, 'help_text') and field.help_text:
                    form_field.help_text = field.help_text
                self.fields[field.name] = form_field
