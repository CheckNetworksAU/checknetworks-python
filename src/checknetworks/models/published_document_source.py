from typing import Literal

PublishedDocumentSource = Literal['link', 'template', 'upload']

PUBLISHED_DOCUMENT_SOURCE_VALUES: set[PublishedDocumentSource] = { 'link', 'template', 'upload',  }

def check_published_document_source(value: str) -> PublishedDocumentSource:
    if value in PUBLISHED_DOCUMENT_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUBLISHED_DOCUMENT_SOURCE_VALUES!r}")
