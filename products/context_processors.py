from .models import Category


def categories(request):
    """
    Makes the category list available to every template, so the
    "Categories" dropdown in the storefront base template works on
    every page, not just the product list.

    The queryset is lazy: the database is only hit if a template
    actually loops over it (pages that never use it cost nothing).
    """

    return {
        "categories": Category.objects.order_by("name"),
    }