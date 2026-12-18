from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_teams_direct_routing_response_200_calling_permissions_kept_item import check_update_teams_direct_routing_response_200_calling_permissions_kept_item
from ..models.update_teams_direct_routing_response_200_calling_permissions_kept_item import UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.teams_direct_routing import TeamsDirectRouting





T = TypeVar("T", bound="UpdateTeamsDirectRoutingResponse200")



@_attrs_define
class UpdateTeamsDirectRoutingResponse200:
    """ 
        Attributes:
            result (TeamsDirectRouting | Unset):
            calling_permissions_kept (list[UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem] | Unset): Present
                only when `callingPermissions` left out a class that is always on. The service keeps it, because 000 and
                freecall are never barred.
     """

    result: TeamsDirectRouting | Unset = UNSET
    calling_permissions_kept: list[UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.teams_direct_routing import TeamsDirectRouting # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        calling_permissions_kept: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions_kept, Unset):
            calling_permissions_kept = []
            for calling_permissions_kept_item_data in self.calling_permissions_kept:
                calling_permissions_kept_item: str = calling_permissions_kept_item_data
                calling_permissions_kept.append(calling_permissions_kept_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result
        if calling_permissions_kept is not UNSET:
            field_dict["callingPermissionsKept"] = calling_permissions_kept

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teams_direct_routing import TeamsDirectRouting # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: TeamsDirectRouting | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = TeamsDirectRouting.from_dict(_result)




        _calling_permissions_kept = d.pop("callingPermissionsKept", UNSET)
        calling_permissions_kept: list[UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem] | Unset = UNSET
        if _calling_permissions_kept is not UNSET:
            calling_permissions_kept = []
            for calling_permissions_kept_item_data in _calling_permissions_kept:
                calling_permissions_kept_item = check_update_teams_direct_routing_response_200_calling_permissions_kept_item(calling_permissions_kept_item_data)



                calling_permissions_kept.append(calling_permissions_kept_item)


        update_teams_direct_routing_response_200 = cls(
            result=result,
            calling_permissions_kept=calling_permissions_kept,
        )


        update_teams_direct_routing_response_200.additional_properties = d
        return update_teams_direct_routing_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
