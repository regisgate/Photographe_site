from django.shortcuts import render, get_object_or_404
from .models import Category, Photo
from .forms import ContactForm


def home(request):
    featured = Photo.objects.filter(is_featured=True)[:12]
    categories = Category.objects.all()
    return render(request, "siteweb/home.html", {
        "featured": featured,
        "categories": categories,
    })

def portfolio(request):
    categories = Category.objects.all()
    return render(request, "siteweb/portfolio_categories.html", {
        "categories": categories,
    })

def portfolio_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    photos = category.photos.all()
    return render(request, "siteweb/portfolio_category.html", {
        "category": category,
        "photos": photos,
    })

def prestation(request):
    return render(request, "siteweb/prestation.html")

def about(request):
    return render(request, "siteweb/about.html")

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "siteweb/contact.html", {
                "form": ContactForm(),
                "success": True
            })
    else:
        form = ContactForm()

    return render(request, "siteweb/contact.html", {"form": form})

