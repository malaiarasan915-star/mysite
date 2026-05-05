from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("welcome to my home page")
def about(request):
    return render(request,'blog/index.html/about.html')
def contact(request):
    return HttpResponse("welcome to my contact page")
def index(request):
    blog_title="latest posts"
    return render(request,'blog/index.html',{'blog_title':blog_title})
    


