from django.shortcuts import render
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def Courses(request):
    return render(request,'Courses.html')
def contact(request):
    return render(request,'contact.html')