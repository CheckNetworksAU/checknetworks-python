from typing import Literal

PsaPushDocumentType = Literal['charges', 'creditNote', 'invoice']

PSA_PUSH_DOCUMENT_TYPE_VALUES: set[PsaPushDocumentType] = { 'charges', 'creditNote', 'invoice',  }

def check_psa_push_document_type(value: str) -> PsaPushDocumentType:
    if value in PSA_PUSH_DOCUMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PSA_PUSH_DOCUMENT_TYPE_VALUES!r}")
