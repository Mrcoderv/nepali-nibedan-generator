from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('browse/', views.BrowseTemplatesView.as_view(), name='browse_templates'),
    path('fill/<slug:slug>/', views.FillTemplateView.as_view(), name='fill_template'),
    path('preview/<int:submission_id>/', views.PreviewDocumentView.as_view(), name='preview_document'),
    path('generate-pdf/<int:submission_id>/', views.GeneratePDFView.as_view(), name='generate_pdf'),
    path('api/address-data/', views.AddressDataView.as_view(), name='address_data'),
    path('ai-generator/', views.AIGeneratorView.as_view(), name='ai_generator'),
]
