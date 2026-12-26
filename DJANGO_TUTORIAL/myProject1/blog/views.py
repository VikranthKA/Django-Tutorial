from django.http import HttpResponse

def home(request):
    return HttpResponse("Blog Home Page")

def about(request):
    return HttpResponse("Blog About Page")

def post_details(request,post_id):
    return HttpResponse(f"<h1>Blog Post Details Page</h1><p>Post ID: {post_id}</p>")

def user_profile(request,username):
    return HttpResponse(f"<h1>User Profile Page</h1><p>Username: {username}</p>")

def article_by_year(request,year):
    return HttpResponse(f"<h1>Articles from the year {year}</h1>")

def article_details(request,year,month):
    return HttpResponse(f"<h1>Articles from {month}/{year}</h1>")