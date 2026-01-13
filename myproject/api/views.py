from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import *
from .permissions import *
from .utils import write_audit

# ---------- AUTH ----------
@api_view(["POST"])
def login(request):
    return Response({
        "token": f'{request.data["userId"]}|{request.data["role"]}|{request.data.get("factoryId","")}'
    })


# ---------- EVIDENCE ----------
@api_view(["POST"])
@permission_classes([IsFactory])
def create_evidence(request):
    ev = Evidence.objects.create(
        factory_id=request.user["factoryId"],
        name=request.data["name"],
        doc_type=request.data["docType"],
        expiry=request.data["expiry"],
        notes=request.data["notes"]
    )
    v = EvidenceVersion.objects.create(
        evidence=ev,
        expiry=request.data["expiry"],
        notes=request.data["notes"]
    )

    write_audit(request.user, "CREATE_EVIDENCE", "Evidence", ev.id, {
        "factoryId": ev.factory_id,
        "docType": ev.doc_type
    })

    return Response({"evidenceId": ev.id, "versionId": v.id})


@api_view(["POST"])
@permission_classes([IsFactory])
def add_version(request, evidence_id):
    ev = Evidence.objects.get(id=evidence_id, factory_id=request.user["factoryId"])
    v = EvidenceVersion.objects.create(
        evidence=ev,
        expiry=request.data["expiry"],
        notes=request.data["notes"]
    )

    write_audit(request.user, "ADD_VERSION", "Version", v.id, {
        "evidenceId": ev.id
    })

    return Response({"versionId": v.id})


# ---------- REQUEST ----------
@api_view(["POST"])
@permission_classes([IsBuyer])
def create_request(request):
    r = Request.objects.create(
        buyer_id=request.user["userId"],
        factory_id=request.data["factoryId"],
        title=request.data["title"]
    )

    for i in request.data["items"]:
        RequestItem.objects.create(
            request=r,
            doc_type=i["docType"]
        )

    write_audit(request.user, "CREATE_REQUEST", "Request", r.id, {
        "factoryId": r.factory_id,
        "buyerId": r.buyer_id
    })

    return Response({"requestId": r.id})


@api_view(["GET"])
@permission_classes([IsFactory])
def factory_requests(request):
    reqs = Request.objects.filter(factory_id=request.user["factoryId"])
    return Response(list(reqs.values()))


@api_view(["POST"])
@permission_classes([IsFactory])
def fulfill_item(request, request_id, item_id):
    item = RequestItem.objects.get(id=item_id, request__factory_id=request.user["factoryId"])
    old = item.status
    item.status = "FULFILLED"
    item.evidence_id = request.data["evidenceId"]
    item.version_id = request.data["versionId"]
    item.save()

    write_audit(request.user, "FULFILL_ITEM", "RequestItem", item.id, {
        "previousStatus": old,
        "newStatus": "FULFILLED"
    })

    return Response({"status": "fulfilled"})


# ---------- AUDIT ----------
@api_view(["GET"])
def audit_logs(request):
    return Response(list(AuditLog.objects.values()))
