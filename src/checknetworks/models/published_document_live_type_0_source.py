from typing import Literal

PublishedDocumentLiveType0Source = Literal['link', 'template', 'upload']

PUBLISHED_DOCUMENT_LIVE_TYPE_0_SOURCE_VALUES: set[PublishedDocumentLiveType0Source] = { 'link', 'template', 'upload',  }

def check_published_document_live_type_0_source(value: str) -> PublishedDocumentLiveType0Source:
    if value in PUBLISHED_DOCUMENT_LIVE_TYPE_0_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUBLISHED_DOCUMENT_LIVE_TYPE_0_SOURCE_VALUES!r}")
