from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.views import LoginView as DjangoLoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from apps.documents.models import DocumentSubmission

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        # Save the user and log them in immediately
        user = form.save()
        login(self.request, user)
        messages.success(self.request, f"स्वागत छ, {user.username}! तपाईंको खाता सफलतापूर्वक सिर्जना भयो।")
        return redirect('home')

    def form_invalid(self, form):
        messages.error(self.request, "कृपया तलका त्रुटिहरू सुधार गर्नुहोस्।")
        return super().form_invalid(form)

class LoginView(DjangoLoginView):
    template_name = 'accounts/login.html'
    
    def form_valid(self, form):
        messages.success(self.request, f"स्वागत छ! तपाईं सफलतापूर्वक लगइन हुनुभयो।")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "गलत प्रयोगकर्ता नाम वा पासवर्ड। कृपया पुन: प्रयास गर्नुहोस्।")
        return super().form_invalid(form)

def logout_view(request):
    logout(request)
    messages.info(request, "तपाईं सफलतापूर्वक लगआउट हुनुभयो।")
    return redirect('home')

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch the user's document generation submissions, ordered by most recent
        context['submissions'] = DocumentSubmission.objects.filter(
            user=self.request.user
        ).order_by('-created_at')
        return context
