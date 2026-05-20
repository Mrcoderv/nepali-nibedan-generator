import os
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, View
from django.contrib import messages
from django.template import Template, Context
from django.http import HttpResponse, JsonResponse
from django.conf import settings
from django.core.files.base import ContentFile
from django.utils.text import slugify
from django.utils.safestring import mark_safe

from .models import Category, DocumentTemplate, TemplateField, DocumentSubmission
from .forms import DynamicDocumentForm

ENGLISH_TO_NEPALI_DIGITS = {
    '0': '०', '1': '१', '2': '२', '3': '३', '4': '४',
    '5': '५', '6': '६', '7': '७', '8': '८', '9': '९'
}

NEPALI_MONTHS = {
    '01': 'वैशाख', '1': 'वैशाख', '०१': 'वैशाख', '१': 'वैशाख',
    '02': 'जेठ', '2': 'जेठ', '०२': 'जेठ', '२': 'जेठ',
    '03': 'असार', '3': 'असार', '०३': 'असार', '३': 'असार',
    '04': 'साउन', '4': 'साउन', '०४': 'साउन', '४': 'साउन',
    '05': 'भदौ', '5': 'भदौ', '०५': 'भदौ', '५': 'भदौ',
    '06': 'असोज', '6': 'असोज', '०६': 'असोज', '६': 'असोज',
    '07': 'कात्तिक', '7': 'कात्तिक', '०७': 'कात्तिक', '७': 'कात्तिक',
    '08': 'मङ्सिर', '8': 'मङ्सिर', '०८': 'मङ्सिर', '८': 'मङ्सिर',
    '09': 'पुस', '9': 'पुस', '०९': 'पुस', '९': 'पुस',
    '10': 'माघ', '१०': 'माघ',
    '11': 'फागुन', '११': 'फागुन',
    '12': 'चैत', '१२': 'चैत'
}

def to_nepali_digits(num_str):
    return ''.join(ENGLISH_TO_NEPALI_DIGITS.get(char, char) for char in str(num_str))

def format_nepali_date_to_words(date_str):
    if not date_str:
        return ""
    
    date_str = str(date_str).replace('/', '-')
    
    # If already formatted, return as is
    if "साल" in date_str or "गते" in date_str:
        return date_str
        
    parts = date_str.split('-')
    if len(parts) == 3:
        year, month, day = parts
        nepali_year = to_nepali_digits(year.strip())
        
        month_key = month.strip()
        nepali_month = NEPALI_MONTHS.get(month_key, month_key)
        if nepali_month == month_key and month_key.startswith('0'):
            nepali_month = NEPALI_MONTHS.get(month_key[1:], month_key)
        elif nepali_month == month_key and month_key.startswith('०'):
            nepali_month = NEPALI_MONTHS.get(month_key[1:], month_key)
            
        day_str = day.strip()
        if day_str.startswith('0') and len(day_str) > 1:
            day_str = day_str[1:]
        elif day_str.startswith('०') and len(day_str) > 1:
            day_str = day_str[1:]
        nepali_day = to_nepali_digits(day_str)
        
        return f"{nepali_year} साल {nepali_month} {nepali_day} गते"
        
    return to_nepali_digits(date_str)

class HomeView(ListView):
    model = DocumentTemplate
    template_name = 'home.html'
    context_object_name = 'templates'

    def get_queryset(self):
        queryset = DocumentTemplate.objects.filter(is_active=True)
        category_slug = self.request.GET.get('category')
        query = self.request.GET.get('q')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if query:
            queryset = queryset.filter(title__icontains=query) | queryset.filter(description__icontains=query)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['active_category'] = self.request.GET.get('category')
        context['query'] = self.request.GET.get('q')
        return context

class BrowseTemplatesView(ListView):
    model = DocumentTemplate
    template_name = 'documents/browse.html'
    context_object_name = 'templates'

    def get_queryset(self):
        queryset = DocumentTemplate.objects.filter(is_active=True)
        category_slug = self.request.GET.get('category')
        query = self.request.GET.get('q')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if query:
            queryset = queryset.filter(title__icontains=query) | queryset.filter(description__icontains=query)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['active_category'] = self.request.GET.get('category')
        context['query'] = self.request.GET.get('q')
        return context

class FillTemplateView(View):
    def get(self, request, slug):
        template = get_object_or_404(DocumentTemplate, slug=slug, is_active=True)
        
        # Prepopulate data if returning from preview
        edit_sub_id = request.GET.get('edit_submission')
        initial_data = {}
        if edit_sub_id:
            submission = get_object_or_404(DocumentSubmission, id=edit_sub_id)
            initial_data = submission.filled_data

        form = DynamicDocumentForm(template=template, initial=initial_data)
        return render(request, 'documents/fill_template.html', {
            'template': template,
            'form': form
        })

    def post(self, request, slug):
        template = get_object_or_404(DocumentTemplate, slug=slug, is_active=True)
        form = DynamicDocumentForm(request.POST, request.FILES, template=template)

        if form.is_valid():
            filled_data = {}
            signature_file = None
            
            # Map forms data
            for field in template.fields.all():
                val = form.cleaned_data.get(field.name)
                
                # Format Date standard output
                if field.field_type == 'date' and val:
                    if hasattr(val, 'strftime'):
                        date_str = val.strftime('%Y-%m-%d')
                    else:
                        date_str = str(val)
                    filled_data[field.name] = format_nepali_date_to_words(date_str)
                # Handle uploaded file / signature fields
                elif field.field_type == 'signature' and val:
                    signature_file = val
                    filled_data[field.name] = '[हस्ताक्षर अपलोड गरिएको छ]'
                elif field.field_type == 'file' and val:
                    # Save standard file reference in JSON
                    filled_data[field.name] = val.name
                else:
                    filled_data[field.name] = str(val) if val is not None else ''

            # Create or update submission
            submission = DocumentSubmission.objects.create(
                template=template,
                user=request.user if request.user.is_authenticated else None,
                filled_data=filled_data,
                signature_file=signature_file
            )

            return redirect('preview_document', submission_id=submission.id)
        
        return render(request, 'documents/fill_template.html', {
            'template': template,
            'form': form
        })

class PreviewDocumentView(View):
    def get(self, request, submission_id):
        submission = get_object_or_404(DocumentSubmission, id=submission_id)
        template = submission.template

        if template:
            # Compile dynamic body using Django's template engine
            filled_data = dict(submission.filled_data)
            
            # Inject signature image tag if signature is uploaded
            if submission.signature_file:
                sig_url = request.build_absolute_uri(submission.signature_file.url)
                filled_data['signature'] = mark_safe(f'<img src="{sig_url}" class="pdf-signature-img" alt="Signature">')
            else:
                filled_data['signature'] = mark_safe('<div style="height: 40px; border-bottom: 1px dashed #ccc; margin-bottom: 5px;"></div>')

            # Render document template
            try:
                body_template = Template(template.body_template)
                context = Context(filled_data)
                rendered_body = body_template.render(context)
            except Exception as e:
                rendered_body = f"<p class='text-red-600 font-bold'>ढाँचा कम्पाइल गर्दा त्रुटि भयो: {str(e)}</p>"
        else:
            rendered_body = submission.custom_body or ""

        return render(request, 'documents/preview.html', {
            'submission': submission,
            'template': template,
            'rendered_body': rendered_body
        })

import mimetypes
from urllib.parse import urlparse


def _load_weasyprint():
    """Import WeasyPrint lazily so app startup/migrations don't fail."""
    import weasyprint
    from weasyprint import HTML
    return weasyprint, HTML

def django_url_fetcher(url, timeout=10, ssl_context=None):
    weasyprint, _ = _load_weasyprint()
    parsed_url = urlparse(url)
    
    # Handle media files locally to prevent single-threaded deadlocks
    if parsed_url.path.startswith(settings.MEDIA_URL):
        rel_path = parsed_url.path[len(settings.MEDIA_URL):]
        file_path = os.path.join(settings.MEDIA_ROOT, rel_path)
        if os.path.exists(file_path):
            mime_type, _ = mimetypes.guess_type(file_path)
            if file_path.endswith('.ttf'):
                mime_type = 'font/ttf'
            elif file_path.endswith('.woff'):
                mime_type = 'font/woff'
            elif file_path.endswith('.woff2'):
                mime_type = 'font/woff2'
            with open(file_path, 'rb') as f:
                return {
                    'string': f.read(),
                    'mime_type': mime_type or 'application/octet-stream'
                }
                
    # Handle static files locally
    if parsed_url.path.startswith(settings.STATIC_URL):
        rel_path = parsed_url.path[len(settings.STATIC_URL):]
        file_path = os.path.join(settings.STATIC_ROOT, rel_path)
        
        # Check in STATICFILES_DIRS if not found in STATIC_ROOT (local dev fallback)
        if not os.path.exists(file_path) and hasattr(settings, 'STATICFILES_DIRS'):
            for static_dir in settings.STATICFILES_DIRS:
                candidate = os.path.join(static_dir, rel_path)
                if os.path.exists(candidate):
                    file_path = candidate
                    break
                    
        if os.path.exists(file_path):
            mime_type, _ = mimetypes.guess_type(file_path)
            if file_path.endswith('.ttf'):
                mime_type = 'font/ttf'
            elif file_path.endswith('.woff'):
                mime_type = 'font/woff'
            elif file_path.endswith('.woff2'):
                mime_type = 'font/woff2'
            with open(file_path, 'rb') as f:
                return {
                    'string': f.read(),
                    'mime_type': mime_type or 'application/octet-stream'
                }
                
    # Fallback to default fetcher
    return weasyprint.default_url_fetcher(url, timeout, ssl_context)

class GeneratePDFView(View):
    def post(self, request, submission_id):
        submission = get_object_or_404(DocumentSubmission, id=submission_id)

        try:
            _, HTML = _load_weasyprint()
        except Exception as e:
            return HttpResponse(
                f"PDF service unavailable on this server: {str(e)}",
                status=503,
            )
        
        # Get customized HTML from inline page editor
        editable_html = request.POST.get('editable_html', '')

        if not editable_html:
            if submission.template:
                # Fallback to compiled html if not passed
                filled_data = dict(submission.filled_data)
                if submission.signature_file:
                    sig_url = request.build_absolute_uri(submission.signature_file.url)
                    filled_data['signature'] = mark_safe(f'<img src="{sig_url}" class="pdf-signature-img" alt="Signature">')
                else:
                    filled_data['signature'] = ''
                
                body_template = Template(submission.template.body_template)
                context = Context(filled_data)
                editable_html = body_template.render(context)
            else:
                editable_html = submission.custom_body or ""

        # Render base HTML that goes to WeasyPrint
        # WeasyPrint needs absolute file paths or localhost URLs to resolve static files
        base_url = request.build_absolute_uri('/')
        
        template_title = submission.template.title if submission.template else (submission.custom_title or "एआई-निर्मित निवेदन")
        context_data = {
            'template_title': template_title,
            'content': editable_html,
        }
        
        # Render the pdf_base.html
        from django.template.loader import render_to_string
        pdf_html = render_to_string('documents/pdf_base.html', context_data)

        # Build PDF using WeasyPrint
        try:
            # base_url is set to the request origin so static files are resolved correctly
            html_obj = HTML(string=pdf_html, base_url=base_url, url_fetcher=django_url_fetcher)
            pdf_bytes = html_obj.write_pdf()
            
            # File name slug
            title_slug = slugify(template_title) or "custom_document"
            pdf_filename = f"{title_slug}_{submission.id}.pdf"

            # If user is authenticated, save the generated PDF under history records
            if request.user.is_authenticated:
                submission.generated_pdf.save(pdf_filename, ContentFile(pdf_bytes), save=True)
            
            # Return PDF to client
            response = HttpResponse(pdf_bytes, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{pdf_filename}"'
            return response
            
        except Exception as e:
            return HttpResponse(f"PDF सिर्जना गर्दा त्रुटि भयो: {str(e)}", status=500)

class AddressDataView(View):
    def get(self, request, *args, **kwargs):
        import json
        import os
        current_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(current_dir, "Nepallocallevelbreakdown")
        
        try:
            with open(os.path.join(data_dir, "provinces.json"), "r", encoding="utf-8") as f:
                provinces = json.load(f)
            with open(os.path.join(data_dir, "districts.json"), "r", encoding="utf-8") as f:
                districts = json.load(f)
            with open(os.path.join(data_dir, "local_levels.json"), "r", encoding="utf-8") as f:
                local_levels = json.load(f)
            with open(os.path.join(data_dir, "local_level_type.json"), "r", encoding="utf-8") as f:
                local_level_types = json.load(f)
                
            types_map = {t["local_level_type_id"]: t["nepali_name"] for t in local_level_types}
            for l in local_levels:
                type_name = types_map.get(l["local_level_type_id"], "")
                l["full_nepali_name"] = f"{l['nepali_name']} {type_name}"
                
            return JsonResponse({
                "provinces": provinces,
                "districts": districts,
                "local_levels": local_levels
            })
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

class AIGeneratorView(View):
    def get(self, request):
        has_key = bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY"))
        return render(request, 'documents/ai_generator.html', {
            'has_key': has_key
        })

    def post(self, request):
        prompt = request.POST.get('prompt', '').strip()
        doc_type = request.POST.get('doc_type', '').strip()
        user_details = request.POST.get('user_details', '').strip()

        if not prompt or not doc_type:
            messages.error(request, "कृपया निवेदनको शीर्षक र विस्तृत विवरण दुबै भर्नुहोस्।")
            return render(request, 'documents/ai_generator.html', {
                'has_key': True,
                'prompt': prompt,
                'doc_type': doc_type,
                'user_details': user_details
            })

        try:
            generated_html = generate_document_content(prompt, doc_type, user_details)
            
            # Create submission without a template
            submission = DocumentSubmission.objects.create(
                template=None,
                user=request.user if request.user.is_authenticated else None,
                custom_title=doc_type,
                custom_body=generated_html,
                filled_data={}
            )
            
            messages.success(request, "एआईले सफलतापूर्वक निवेदन तयार पारेको छ!")
            return redirect('preview_document', submission_id=submission.id)
        except Exception as e:
            messages.error(request, f"निवेदन तयार गर्दा समस्या आयो: {str(e)}")
            return render(request, 'documents/ai_generator.html', {
                'has_key': True,
                'prompt': prompt,
                'doc_type': doc_type,
                'user_details': user_details
            })

def generate_document_content(prompt, doc_type, user_details):
    import os
    import json
    import urllib.request
    
    gemini_key = os.environ.get("GEMINI_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    
    system_prompt = (
        "You are an expert Nepali legal and formal document writer. Your task is to generate a formal "
        "Nepali Nibedan (निवेदन) or formal document based on the user's description. "
        "Follow these strict requirements:\n"
        "1. Write the document completely in formal Nepali (Devanagari script).\n"
        "2. Format the response strictly in clean HTML inside a <div> tag. DO NOT wrap it in markdown code blocks like ```html ... ``` or ```. Return only the raw HTML code.\n"
        "3. Use standard Nepali formatting for a nibedan: date at the top right, recipient address/designation on the left, subject (विषय) centered, formal salutation (महोदय), structured body paragraphs, and formal closing (निवेदक) at the bottom.\n"
        "4. Use clean and basic HTML elements: <p>, <strong>, <br>, <ul>, <li>. Do not add complex CSS styles or custom layout wrappers, as this HTML will be editable and converted to PDF using WeasyPrint.\n"
        "5. Ensure the document is polished, free of typos, and ready to be printed."
    )
    
    user_prompt = f"Document Type/Title: {doc_type}\nDetails & Context: {prompt}\n"
    if user_details:
        user_prompt += f"Personalization Info (Use these names/details in the document where appropriate):\n{user_details}"
        
    if gemini_key:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{
                "parts": [{
                    "text": f"{system_prompt}\n\nUser request:\n{user_prompt}"
                }]
            }]
        }
        
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                res_data = json.loads(response.read().decode("utf-8"))
                text = res_data["candidates"][0]["content"]["parts"][0]["text"]
                return clean_ai_html(text)
        except Exception as e:
            raise Exception(f"Gemini API request failed: {str(e)}")
            
    elif openai_key:
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {openai_key}"
        }
        payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.3
        }
        
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                res_data = json.loads(response.read().decode("utf-8"))
                text = res_data["choices"][0]["message"]["content"]
                return clean_ai_html(text)
        except Exception as e:
            raise Exception(f"OpenAI API request failed: {str(e)}")
            
    else:
        raise Exception("No AI API keys configured. Please set GEMINI_API_KEY or OPENAI_API_KEY in your environment.")

def clean_ai_html(html_text):
    html_text = html_text.strip()
    if html_text.startswith("```html"):
        html_text = html_text[7:]
    elif html_text.startswith("```"):
        html_text = html_text[3:]
    if html_text.endswith("```"):
        html_text = html_text[:-3]
    return html_text.strip()
