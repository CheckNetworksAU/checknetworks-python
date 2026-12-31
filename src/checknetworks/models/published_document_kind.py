from typing import Literal

PublishedDocumentKind = Literal['accessibility', 'emergency-calls', 'networks', 'payment-assistance', 'port-verification', 'priority-assistance', 'products', 'security', 'support', 'terms']

PUBLISHED_DOCUMENT_KIND_VALUES: set[PublishedDocumentKind] = { 'accessibility', 'emergency-calls', 'networks', 'payment-assistance', 'port-verification', 'priority-assistance', 'products', 'security', 'support', 'terms',  }

def check_published_document_kind(value: str) -> PublishedDocumentKind:
    if value in PUBLISHED_DOCUMENT_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUBLISHED_DOCUMENT_KIND_VALUES!r}")
