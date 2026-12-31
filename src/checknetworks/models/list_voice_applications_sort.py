from typing import Literal

ListVoiceApplicationsSort = Literal['-createdAt', '-name', 'createdAt', 'name']

LIST_VOICE_APPLICATIONS_SORT_VALUES: set[ListVoiceApplicationsSort] = { '-createdAt', '-name', 'createdAt', 'name',  }

def check_list_voice_applications_sort(value: str) -> ListVoiceApplicationsSort:
    if value in LIST_VOICE_APPLICATIONS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_VOICE_APPLICATIONS_SORT_VALUES!r}")
