from django.shortcuts import render, redirect
from .models import Item
def home(request):
    return render(request, "market/home.html")
# Sell item
def add_item(request):
    if request.method == "POST":
        name = request.POST.get("name")
        quantity = request.POST.get("quantity")
        price = request.POST.get("price")
        location = request.POST.get("location")

        Item.objects.create(
            name=name,
            quantity=quantity,
            price=price,
            location=location
        )
        return redirect("/sell/")

    return render(request, "market/sell.html")

# Buy items
def buy_items(request):
    query = request.GET.get("q")  # Get search query from URL
    if query:
        items = Item.objects.filter(name__icontains=query)  # Filter by name (case-insensitive)
    else:
        items = Item.objects.all()
    return render(request, "market/buy.html", {"items": items, "query": query})
