from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def courses(request):
    return render(request, 'courses.html')

def all_courses(request):
    return render(request, 'all-courses.html')

def ranking(request):
    return render(request, 'ranking.html')

def professors(request):
    return render(request, 'professors.html')

def lessons(request):
    return render(request, 'lessons.html')

def tools(request):
    return render(request, 'tools.html')