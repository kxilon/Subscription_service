from django.http import HttpResponseForbidden


from subscriptions.models import UserSubscription


class ActiveSubscriptionMiddleware:
    def __init__(self, get_response):
        self._get_response = get_response # ссылка на след мидлвар

    def __call__(self, request): # вызывается на каждый http

        if not request.path.startswith('/prod/orders'):
            return self._get_response(request)

        if not request.user.is_authenticated:
            return HttpResponseForbidden("пользователь не авторизован")

        has_subscription = UserSubscription.objects.filter(user=request.user).exists()

        if has_subscription:
            return self._get_response(request)
        else:
            return HttpResponseForbidden("У вас нет активной подписки")




