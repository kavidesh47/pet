from django.shortcuts import render
from app.models import product
# Create your views here.
def index_page(request):
    return render(request,'index.html')

def about_page(request):
    return render(request,'about.html')


def contact_page(request):
    return render(request,'contact.html')

def products_page(request):
    a=product.objects.all()
    return render(request,'products.html',{'a':a})