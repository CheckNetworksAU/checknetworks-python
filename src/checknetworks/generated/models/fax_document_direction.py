from typing import Literal

FaxDocumentDirection = Literal['inbound', 'outbound']

FAX_DOCUMENT_DIRECTION_VALUES: set[FaxDocumentDirection] = { 'inbound', 'outbound',  }

def check_fax_document_direction(value: str) -> FaxDocumentDirection:
    if value in FAX_DOCUMENT_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_DOCUMENT_DIRECTION_VALUES!r}")
