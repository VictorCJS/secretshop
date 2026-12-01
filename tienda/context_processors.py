from django.conf import settings

def redes_sociales(request):
    return {
        "TIKTOK_URL": settings.TIKTOK_URL,
        "INSTAGRAM_URL": settings.INSTAGRAM_URL,
        "FACEBOOK_URL": settings.FACEBOOK_URL,
    }