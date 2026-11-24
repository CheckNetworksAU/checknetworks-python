from typing import Literal

AuditLogEntryActorType = Literal['apiKey', 'support', 'system', 'user']

AUDIT_LOG_ENTRY_ACTOR_TYPE_VALUES: set[AuditLogEntryActorType] = { 'apiKey', 'support', 'system', 'user',  }

def check_audit_log_entry_actor_type(value: str) -> AuditLogEntryActorType:
    if value in AUDIT_LOG_ENTRY_ACTOR_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AUDIT_LOG_ENTRY_ACTOR_TYPE_VALUES!r}")
