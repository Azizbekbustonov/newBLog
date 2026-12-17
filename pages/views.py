from django.views.generic import TemplateView
from django.views.generic import ListView



class HomePageView(TemplateView):
    template_name = 'home.html'

class YonalishlarPageView(TemplateView):
    template_name = 'yonalishlar.html'

class HaqidaPageView(TemplateView):
    template_name = 'haqida.html'

class BoglanishPageView(TemplateView):
    template_name = 'boglanish.html'
