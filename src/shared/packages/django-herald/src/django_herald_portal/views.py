from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET
from django_pyforge.access import require_station_role
from django_pyforge.flags import evaluate_boolean

from django_herald_portal import herald_guard
from django_herald_portal.deck_viewer import list_published_decks, viewer_context

DECK_VIEWER_FLAG = "pyforge.herald.deck_viewer"


def _deck_viewer_enabled() -> bool:
    return evaluate_boolean(DECK_VIEWER_FLAG, default=False)


def herald_portal_unavailable(request: HttpRequest, **kwargs: object) -> HttpResponse:
    """Answer every herald path with the 404 reason while herald is absent (Story 37.1).

    The view takes any method. ``CsrfViewMiddleware`` runs first, though: an unsafe
    method (POST, PUT, PATCH, DELETE) without a CSRF token is refused with 403
    before this view runs, exactly as it is with herald present.
    """
    del request, kwargs  # one body for every herald path while herald is absent
    reason = herald_guard.portal_absent_reason()
    return HttpResponse(reason, status=404, content_type="text/plain")


@require_GET
@require_station_role("herald")
def chrome_home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "herald_portal/home.html",
        {"deck_viewer_enabled": _deck_viewer_enabled()},
    )


@require_GET
@require_station_role("herald")
def deck_list(request: HttpRequest) -> HttpResponse:
    if not _deck_viewer_enabled():
        raise Http404
    decks = list_published_decks()
    return render(request, "herald_portal/deck_list.html", {"decks": decks})


@require_GET
@require_station_role("herald")
def deck_view(request: HttpRequest, slug: str) -> HttpResponse:
    if not _deck_viewer_enabled():
        raise Http404
    context = viewer_context(slug)
    if context is None:
        raise Http404
    return render(request, "herald_portal/deck_view.html", {"deck": context})
