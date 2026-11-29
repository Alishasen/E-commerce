from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from products.models import Product
from .models import Wishlist


@login_required
def add_to_wishlist(request, pk):

    product = get_object_or_404(
        Product,
        pk=pk,
    )

    _, created = Wishlist.objects.get_or_create(
        user=request.user,
        product=product,
    )

    if created:
        messages.success(
            request,
            "Added to your wishlist.",
        )
    else:
        messages.info(
            request,
            "This item is already in your wishlist.",
        )

    return redirect(
        "products:storefront_product_detail",
        pk=product.pk,
    )


@login_required
def remove_from_wishlist(request, pk):

    product = get_object_or_404(
        Product,
        pk=pk,
    )

    deleted_count, _ = Wishlist.objects.filter(
        user=request.user,
        product=product,
    ).delete()

    if deleted_count:
        messages.success(
            request,
            "Removed from your wishlist.",
        )

    return redirect(
        "products:storefront_product_detail",
        pk=product.pk,
    )


@login_required
def wishlist_list(request):

    wishlist_items = (
        Wishlist.objects
        .filter(user=request.user)
        .select_related("product")
        .prefetch_related("product__images")
    )

    return render(
        request,
        "wishlist/wishlist.html",
        {
            "wishlist_items": wishlist_items,
        },
    )
