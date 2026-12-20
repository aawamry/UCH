import logging
from allauth.socialaccount.templatetags.socialaccount import provider_login_url
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import redirect, render

logger = logging.getLogger("backend")

def custom_404(request, exception):
        try:
            return render(request, "404.html", status=404)
        except Exception as e:
            return HttpResponse(f"An error occurred while rendering 404 page: {e}")


def _safe_provider_url(request, provider_id):
    try:
        return provider_login_url(request, provider_id)
    except Exception:
        return f"/accounts/{provider_id}/login/"


def home(request):
    try:
        client_ip = request.META.get("REMOTE_ADDR", "unknown")
        error_message = None

        if request.method == "POST":
            username = request.POST.get("username", "").strip()
            password = request.POST.get("password", "")
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                logger.info("User %s signed in on UCH home from %s", user.pk, client_ip)
                next_url = request.GET.get("next") or "/"
                return redirect(next_url)

            logger.warning("Failed sign-in attempt for '%s' from %s", username, client_ip)
            error_message = "Invalid credentials. Please try again."
        else:
            logger.info("Home view requested by %s", client_ip)

        context = {
            "service": "UCH IAM & SSO",
            "error_message": error_message,
            "google_login_url": _safe_provider_url(request, "google"),
            "microsoft_login_url": _safe_provider_url(request, "microsoft"),
        }
        return render(request, "home.html", context, status=200)
    except Exception as e:
        logger.exception("Error in home view: %s", e)
        return HttpResponse("An internal error occurred.", status=500)

