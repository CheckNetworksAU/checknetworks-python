from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_radius_user_online_response_200_result_type_0_source import check_get_data_radius_user_online_response_200_result_type_0_source
from ..models.get_data_radius_user_online_response_200_result_type_0_source import GetDataRadiusUserOnlineResponse200ResultType0Source
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetDataRadiusUserOnlineResponse200ResultType0")



@_attrs_define
class GetDataRadiusUserOnlineResponse200ResultType0:
    """ 
        Attributes:
            id (str):  Example: USR123456789011.
            source (GetDataRadiusUserOnlineResponse200ResultType0Source): Where the answer came from: our own RADIUS
                sessions, Kinetix's RADIUS, read live, or Opticomm's session history.
            online (bool):
            retrieved_at (datetime.datetime | Unset): For an `opticomm` answer only: when Opticomm reported it.
     """

    id: str
    source: GetDataRadiusUserOnlineResponse200ResultType0Source
    online: bool
    retrieved_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str = self.source

        online = self.online

        retrieved_at: str | Unset = UNSET
        if not isinstance(self.retrieved_at, Unset):
            retrieved_at = self.retrieved_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "source": source,
            "online": online,
        })
        if retrieved_at is not UNSET:
            field_dict["retrievedAt"] = retrieved_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        source = check_get_data_radius_user_online_response_200_result_type_0_source(d.pop("source"))




        online = d.pop("online")

        _retrieved_at = d.pop("retrievedAt", UNSET)
        retrieved_at: datetime.datetime | Unset
        if isinstance(_retrieved_at,  Unset):
            retrieved_at = UNSET
        else:
            retrieved_at = datetime.datetime.fromisoformat(_retrieved_at)




        get_data_radius_user_online_response_200_result_type_0 = cls(
            id=id,
            source=source,
            online=online,
            retrieved_at=retrieved_at,
        )


        get_data_radius_user_online_response_200_result_type_0.additional_properties = d
        return get_data_radius_user_online_response_200_result_type_0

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
