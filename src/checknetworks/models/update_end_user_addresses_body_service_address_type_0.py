from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_address_state import check_end_user_address_state
from ..models.end_user_address_state import EndUserAddressState
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateEndUserAddressesBodyServiceAddressType0")



@_attrs_define
class UpdateEndUserAddressesBodyServiceAddressType0:
    """ 
        Attributes:
            line1 (str):  Example: 12 Example Street.
            suburb (str):  Example: Brisbane City.
            state (EndUserAddressState):  Example: QLD.
            postcode (str):  Example: 4000.
            line2 (None | str | Unset):
            line3 (None | str | Unset):
            gnaf_id (None | str | Unset): The address's id from `GET /addresses/search`, when picked from it.
     """

    line1: str
    suburb: str
    state: EndUserAddressState
    postcode: str
    line2: None | str | Unset = UNSET
    line3: None | str | Unset = UNSET
    gnaf_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        line1 = self.line1

        suburb = self.suburb

        state: str = self.state

        postcode = self.postcode

        line2: None | str | Unset
        if isinstance(self.line2, Unset):
            line2 = UNSET
        else:
            line2 = self.line2

        line3: None | str | Unset
        if isinstance(self.line3, Unset):
            line3 = UNSET
        else:
            line3 = self.line3

        gnaf_id: None | str | Unset
        if isinstance(self.gnaf_id, Unset):
            gnaf_id = UNSET
        else:
            gnaf_id = self.gnaf_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "line1": line1,
            "suburb": suburb,
            "state": state,
            "postcode": postcode,
        })
        if line2 is not UNSET:
            field_dict["line2"] = line2
        if line3 is not UNSET:
            field_dict["line3"] = line3
        if gnaf_id is not UNSET:
            field_dict["gnafId"] = gnaf_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        line1 = d.pop("line1")

        suburb = d.pop("suburb")

        state = check_end_user_address_state(d.pop("state"))




        postcode = d.pop("postcode")

        def _parse_line2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line2 = _parse_line2(d.pop("line2", UNSET))


        def _parse_line3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line3 = _parse_line3(d.pop("line3", UNSET))


        def _parse_gnaf_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gnaf_id = _parse_gnaf_id(d.pop("gnafId", UNSET))


        update_end_user_addresses_body_service_address_type_0 = cls(
            line1=line1,
            suburb=suburb,
            state=state,
            postcode=postcode,
            line2=line2,
            line3=line3,
            gnaf_id=gnaf_id,
        )


        update_end_user_addresses_body_service_address_type_0.additional_properties = d
        return update_end_user_addresses_body_service_address_type_0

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
