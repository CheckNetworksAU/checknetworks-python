from typing import Literal

PublishedDocumentVersionsItemSource = Literal['link', 'template', 'upload']

PUBLISHED_DOCUMENT_VERSIONS_ITEM_SOURCE_VALUES: set[PublishedDocumentVersionsItemSource] = { 'link', 'template', 'upload',  }

def check_published_document_versions_item_source(value: str) -> PublishedDocumentVersionsItemSource:
    if value in PUBLISHED_DOCUMENT_VERSIONS_ITEM_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUBLISHED_DOCUMENT_VERSIONS_ITEM_SOURCE_VALUES!r}")
