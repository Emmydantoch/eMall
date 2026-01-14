from django.shortcuts import render
from django.http import HttpResponse
from . models import Feature

# Create your views here.
def index(request):
    feature1 = Feature()
    feature1.icon = "bi bi-easel"
    feature1.id = 0
    feature1.title = "Fast"
    feature1.description = "Our Service is very Quick"
    
    feature2 = Feature()
    feature2.icon = "bi bi-shield"
    feature2.id = 1
    feature2.title = "Durable"
    feature2.description = "Our products are very Durable"

    feature3 = Feature()
    feature3.icon = "bi bi-geo-alt"
    feature3.id = 2
    feature3.title = "Reliable"
    feature3.description = "Our Service are very Reliable"

    feature4 = Feature()
    feature4.icon = "bi bi-currency-dollar"
    feature4.id = 3
    feature4.title = "Affordable"
    feature4.description = "Our Service is very Affordable"

    feature5 = Feature()
    feature5.icon = "bi bi-leaf"
    feature5.id = 4
    feature5.title = "Eco-Friendly"
    feature5.description = "Our products are Eco-Friendly"

    features = [feature1, feature2, feature3, feature4, feature5]

    return render(request, 'index.html' , {'features': features})