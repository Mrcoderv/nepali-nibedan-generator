import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.documents.views import generate_document_content

try:
    print("Generating document content via Gemini API...")
    content = generate_document_content(
        prompt="मेरो नयाँ घरको लागि बिजुलीको मिटर जडान गर्न विद्युत प्राधिकरणलाई सिफारिस पत्र तयार पार्नुहोस्।",
        doc_type="घरायसी बत्ती जडान सिफारिस",
        user_details="नाम: श्याम बहादुर श्रेष्ठ, ठेगाना: ललितपुर महानगरपालिका वडा नं. ४"
    )
    print("\n--- Generated HTML Content ---")
    print(content[:800] + "\n..." if len(content) > 800 else content)
    print("------------------------------")
    print("AI generation successfully verified!")
except Exception as e:
    print("Error during generation:", e)
