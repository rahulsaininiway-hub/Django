from django.shortcuts import render
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def culture(request):
    return render(request,'culture.html')
def places(request):
    return render(request,'places.html')