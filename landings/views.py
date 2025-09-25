from django.views.generic import TemplateView

class HomePageView(TemplateView):
    template_name = "landings/home.html"

class AboutPageView(TemplateView):
    template_name = "landings/about.html"

class ContactPageView(TemplateView):
    template_name = "landings/contact.html"