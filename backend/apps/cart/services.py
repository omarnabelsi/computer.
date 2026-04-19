from .models import Cart


def get_or_create_active_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user, is_active=True)
    return cart
