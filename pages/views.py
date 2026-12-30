from django.shortcuts import render
def home(request):
    context = {"page_title": "Home", "welcome_message": "welcome to our django class site."}
    return render(request, "pages/home.html", context)

def about(request):
    context = {"page_title": "About", "course_name": "Django foundations"}
    return render(request, "pages/about.html", context)
# Create your views here.
