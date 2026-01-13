from django.db import models

import uuid

class Evidence(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    factory_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    doc_type = models.CharField(max_length=50)
    expiry = models.DateField()
    notes = models.TextField()

class EvidenceVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    evidence = models.ForeignKey(Evidence, on_delete=models.CASCADE)
    expiry = models.DateField()
    notes = models.TextField()

class Request(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    buyer_id = models.CharField(max_length=20)
    factory_id = models.CharField(max_length=20)
    title = models.CharField(max_length=100)

class RequestItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    request = models.ForeignKey(Request, on_delete=models.CASCADE)
    doc_type = models.CharField(max_length=50)
    status = models.CharField(max_length=20, default="PENDING")
    evidence_id = models.UUIDField(null=True)
    version_id = models.UUIDField(null=True)

class AuditLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    actor_user_id = models.CharField(max_length=20)
    actor_role = models.CharField(max_length=20)
    action = models.CharField(max_length=50)
    object_type = models.CharField(max_length=50)
    object_id = models.CharField(max_length=50)
    metadata = models.JSONField()
