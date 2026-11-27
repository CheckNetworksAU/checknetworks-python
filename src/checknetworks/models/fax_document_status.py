from typing import Literal

FaxDocumentStatus = Literal['delivered', 'dialing', 'emailed', 'failed', 'pending', 'received', 'rendering', 'sending', 'sent']

FAX_DOCUMENT_STATUS_VALUES: set[FaxDocumentStatus] = { 'delivered', 'dialing', 'emailed', 'failed', 'pending', 'received', 'rendering', 'sending', 'sent',  }

def check_fax_document_status(value: str) -> FaxDocumentStatus:
    if value in FAX_DOCUMENT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_DOCUMENT_STATUS_VALUES!r}")
