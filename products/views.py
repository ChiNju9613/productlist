from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Product

def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'products/signup.html', {'form':form})

@login_required
def product_list(request):
    products = Product.objects.filter(user=request.user)

    if request.method == 'POST':
        name = request.POST['name']
        quantity = request.POST['quantity']
        Product.objects.create(
            user=request.user,
            name=name,
            quantity=quantity
        )
        return redirect('product_list')

    return render(request, 'products/product_list.html', {'products': products})


@login_required
def download_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="products.pdf"'

    p = canvas.Canvas(response)
    y = 800

    p.setFont("Helvetica-Bold", 14)
    p.drawString(200, y, "My Product List")
    y -= 40

    p.setFont("Helvetica", 12)
    products = Product.objects.filter(user=request.user)

    for product in products:
        p.drawString(100, y, f"{product.name} - Quantity: {product.quantity}")
        y -= 20

    p.showPage()
    p.save()
    return response