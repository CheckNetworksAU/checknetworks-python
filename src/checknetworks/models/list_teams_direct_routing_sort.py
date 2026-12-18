from typing import Literal

ListTeamsDirectRoutingSort = Literal['-createdAt', '-name', 'createdAt', 'name']

LIST_TEAMS_DIRECT_ROUTING_SORT_VALUES: set[ListTeamsDirectRoutingSort] = { '-createdAt', '-name', 'createdAt', 'name',  }

def check_list_teams_direct_routing_sort(value: str) -> ListTeamsDirectRoutingSort:
    if value in LIST_TEAMS_DIRECT_ROUTING_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TEAMS_DIRECT_ROUTING_SORT_VALUES!r}")
