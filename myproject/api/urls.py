from django.urls import path
from api.views import *
urlpatterns = [
    path("auth/login", login),
    path("evidence", create_evidence),
    path("evidence/<uuid:evidence_id>/versions", add_version),
    path("requests", create_request),
    path("factory/requests", factory_requests),
    path("requests/<uuid:request_id>/items/<uuid:item_id>/fulfill", fulfill_item),
    path("audit", audit_logs),
]
