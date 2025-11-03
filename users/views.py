from django.http import HttpResponse

def home(request):
    return HttpResponse("<h2>Welcome to the Home Page!</h2>")

def user(request, id):
    return HttpResponse(f"<h3>This is the user page with id: {id}</h3>")
