from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ShowTransitBgpPasswordResponse200Result")



@_attrs_define
class ShowTransitBgpPasswordResponse200Result:
    """ 
        Attributes:
            service_number (str):  Example: IPT612021859279.
            password (str): The session password.
            shown_at (datetime.datetime):
     """

    service_number: str
    password: str
    shown_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_number = self.service_number

        password = self.password

        shown_at = self.shown_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "password": password,
            "shownAt": shown_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        password = d.pop("password")

        shown_at = datetime.datetime.fromisoformat(d.pop("shownAt"))




        show_transit_bgp_password_response_200_result = cls(
            service_number=service_number,
            password=password,
            shown_at=shown_at,
        )


        show_transit_bgp_password_response_200_result.additional_properties = d
        return show_transit_bgp_password_response_200_result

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
