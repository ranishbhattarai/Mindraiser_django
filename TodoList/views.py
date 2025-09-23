from django.shortcuts import render,HttpResponse

# Create your views here.
# def home(request):
#     return HttpResponse("<h1>This is home page of TodoList app</h1>")

# #contact page
# def contact(request):
#     return HttpResponse("<h1>This is contact page of TodoList app</h1>")

# #about page
# def about(request):
#     return HttpResponse("<h1>This is about page of TodoList app</h1>")

def home(request):
    people = [{
        'id': 1, 'name': 'John Doe',
        'age': 30,
    },
    {
        'id': 2, 'name': 'Jane Smith',
        'age': 25,
    },
    {
        'id': 3, 'name': 'Alice Johnson',
        'age': 28,
    }]
    context = {'people': people}
    return render(request, 'home.html', context)

def base(request):
    return render(request, 'base.html')