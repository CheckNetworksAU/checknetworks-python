from typing import Literal

EndUserNoteAuthorType = Literal['apiKey', 'user']

END_USER_NOTE_AUTHOR_TYPE_VALUES: set[EndUserNoteAuthorType] = { 'apiKey', 'user',  }

def check_end_user_note_author_type(value: str) -> EndUserNoteAuthorType:
    if value in END_USER_NOTE_AUTHOR_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_NOTE_AUTHOR_TYPE_VALUES!r}")
