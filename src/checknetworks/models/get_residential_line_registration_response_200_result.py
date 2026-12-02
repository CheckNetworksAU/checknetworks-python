from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_residential_line_registration_response_200_result_registrations_item import GetResidentialLineRegistrationResponse200ResultRegistrationsItem





T = TypeVar("T", bound="GetResidentialLineRegistrationResponse200Result")



@_attrs_define
class GetResidentialLineRegistrationResponse200Result:
    """ 
        Attributes:
            username (None | str | Unset): The line's SIP username. Example: r800321-3fa9c1.
            registered (bool | Unset): Whether the line currently has at least one active SIP registration. Example: True.
            registrations (list[GetResidentialLineRegistrationResponse200ResultRegistrationsItem] | Unset): The line's
                currently active SIP registrations.
     """

    username: None | str | Unset = UNSET
    registered: bool | Unset = UNSET
    registrations: list[GetResidentialLineRegistrationResponse200ResultRegistrationsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_residential_line_registration_response_200_result_registrations_item import GetResidentialLineRegistrationResponse200ResultRegistrationsItem # noqa: PLC0415
        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        registered = self.registered

        registrations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.registrations, Unset):
            registrations = []
            for registrations_item_data in self.registrations:
                registrations_item = registrations_item_data.to_dict()
                registrations.append(registrations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if username is not UNSET:
            field_dict["username"] = username
        if registered is not UNSET:
            field_dict["registered"] = registered
        if registrations is not UNSET:
            field_dict["registrations"] = registrations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_residential_line_registration_response_200_result_registrations_item import GetResidentialLineRegistrationResponse200ResultRegistrationsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))


        registered = d.pop("registered", UNSET)

        _registrations = d.pop("registrations", UNSET)
        registrations: list[GetResidentialLineRegistrationResponse200ResultRegistrationsItem] | Unset = UNSET
        if _registrations is not UNSET:
            registrations = []
            for registrations_item_data in _registrations:
                registrations_item = GetResidentialLineRegistrationResponse200ResultRegistrationsItem.from_dict(registrations_item_data)



                registrations.append(registrations_item)


        get_residential_line_registration_response_200_result = cls(
            username=username,
            registered=registered,
            registrations=registrations,
        )


        get_residential_line_registration_response_200_result.additional_properties = d
        return get_residential_line_registration_response_200_result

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
