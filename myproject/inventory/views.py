
from django.shortcuts import render
from .models import Products, Categories, Tags

def product_list(request):

    # Get all products
    products = Products.objects.select_related(
        "category"
    ).prefetch_related("tags").all()

    # Get filter values from the URL
    search_description = request.GET.get("description", "").strip()
    category_id = request.GET.get("category", "")
    selected_tags = request.GET.getlist("tags")

    # Filter by product description
    if search_description:
        products = products.filter(
            description__icontains=search_description
        )

    # Filter by category
    if category_id:
        products = products.filter(
            category_id=category_id
        )

    # Filter by tags
    if selected_tags:
        products = products.filter(
            tags__id__in=selected_tags
        ).distinct()

    # Get categories and tags for dropdowns
    categories = Categories.objects.all().order_by("name")
    tags = Tags.objects.all().order_by("name")

    context = {
        "products": products,
        "categories": categories,
        "tags": tags,
        "search_description": search_description,
        "selected_category": category_id,
        "selected_tag_ids": selected_tags,
    }

    return render(
        request,
        "inventory/product_list.html",
        context
    )
