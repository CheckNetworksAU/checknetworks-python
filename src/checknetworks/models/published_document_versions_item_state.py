from typing import Literal

PublishedDocumentVersionsItemState = Literal['current', 'superseded', 'taken_down', 'withdrawn']

PUBLISHED_DOCUMENT_VERSIONS_ITEM_STATE_VALUES: set[PublishedDocumentVersionsItemState] = { 'current', 'superseded', 'taken_down', 'withdrawn',  }

def check_published_document_versions_item_state(value: str) -> PublishedDocumentVersionsItemState:
    if value in PUBLISHED_DOCUMENT_VERSIONS_ITEM_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUBLISHED_DOCUMENT_VERSIONS_ITEM_STATE_VALUES!r}")
