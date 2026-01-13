def write_audit(user, action, object_type, object_id, metadata):
    from .models import AuditLog

    # 🔐 Ensure JSON serializable
    safe_metadata = {}
    for k, v in metadata.items():
        safe_metadata[k] = str(v) if hasattr(v, "hex") else v

    AuditLog.objects.create(
        actor_user_id=user["userId"],
        actor_role=user["role"],
        action=action,
        object_type=object_type,
        object_id=str(object_id),
        metadata=safe_metadata
    )
