from django.shortcuts import render
from django.http import HttpResponse

def custom_404_view(request, exception):
        try:
            return render(request, "404.html", status=404)
        except Exception as e:
            return HttpResponse(f"An error occurred while rendering 404 page: {e}")


def home(request):
        try:
            return HttpResponse("Hello, World!")
        except Exception as e:
            return HttpResponse(f"An error occurred: {e}")