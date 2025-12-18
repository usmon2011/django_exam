from django.shortcuts import render
from django.views.generic import TemplateView

from app.models import Contact


class IndexView(TemplateView):
    template_name = 'index.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['contact'] = Contact.objects.all()
        return context


