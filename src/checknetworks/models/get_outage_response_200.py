from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.network_outage import NetworkOutage





T = TypeVar("T", bound="GetOutageResponse200")



@_attrs_define
class GetOutageResponse200:
    """ 
        Attributes:
            result (NetworkOutage): One entry from the Check Networks outage register, as published under the
                Telecommunications (Customer Communications for Outages) Industry Standard 2024 (Part 4), or a planned
                maintenance window you were sent notice of. Field values match the public register at
                https://status.checknetworks.tools. For a planned window, `startedAt` and `estimatedRestorationAt` are the
                window's start and end, and `additionalInfo` describes its impact.
     """

    result: NetworkOutage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        d = dict(src_dict)
        result = NetworkOutage.from_dict(d.pop("result"))




        get_outage_response_200 = cls(
            result=result,
        )


        get_outage_response_200.additional_properties = d
        return get_outage_response_200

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
