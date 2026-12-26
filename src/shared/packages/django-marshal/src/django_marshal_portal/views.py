from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET
from django_pyforge.access import require_station_role
from django_pyforge.assertion.client import PortalClient
from django_pyforge.assertion.schema import CLAIM_SUB
from django_pyforge.roles import claims_from_request

from django_marshal_portal.mcp_asgi import WATCH_TOOL


@require_GET
@require_station_role("marshal")
def chrome_home(request: HttpRequest) -> HttpResponse:
    homes = PortalClient().list_loop_homes()
    return render(request, "marshal_portal/home.html", {"loop_homes": homes})


@require_GET
@require_station_role("marshal")
def watch_report(request: HttpRequest) -> HttpResponse:
    """Render ``marshal watch`` for a selected project/run/fleet (Story 44.4)."""
    project = (request.GET.get("project") or "").strip() or None
    run = (request.GET.get("run") or "").strip() or None
    fleet = request.GET.get("fleet") in {"1", "true", "on", "yes"}
    roles = list(getattr(request, "idp_roles", []) or [])
    # The caller's own subject, read from this request's claims (steward Story 133.4): nothing sets an
    # ``idp_sub`` attribute, and a caller with no subject claim runs as ``marshal-portal`` and shares its
    # rate-limit bucket.
    sub = (claims_from_request(request) or {}).get(CLAIM_SUB) or "marshal-portal"
    report = PortalClient().call(
        "marshal",
        WATCH_TOOL,
        {"project": project, "run": run, "fleet": fleet},
        sub=str(sub),
        roles=roles,
    )
    return render(
        request,
        "marshal_portal/watch.html",
        {
            "report": report,
            "project": project,
            "run": run,
            "fleet": fleet,
        },
    )
