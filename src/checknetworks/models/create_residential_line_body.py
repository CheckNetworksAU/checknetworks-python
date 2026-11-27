from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_residential_line_body_plan import check_create_residential_line_body_plan
from ..models.create_residential_line_body_plan import CreateResidentialLineBodyPlan
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateResidentialLineBody")



@_attrs_define
class CreateResidentialLineBody:
    """ 
        Attributes:
            plan (CreateResidentialLineBodyPlan):
            emergency_address_id (UUID): One of your emergency addresses, from `GET /emergency-addresses`. It is where the
                line's number will be lodged. Another account's address, or an unknown one, is a 422.
            name (None | str | Unset): A friendly name for the line. Example: Smith Home Line.
            end_user (None | str | Unset): The end user this line is for, by its public number. It must be one of your end
                users, and not archived. Any other number is a 422. Leave it out, or send null, to make the line your own.
                Example: 100042.
     """

    plan: CreateResidentialLineBodyPlan
    emergency_address_id: UUID
    name: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        plan: str = self.plan

        emergency_address_id = str(self.emergency_address_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "plan": plan,
            "emergencyAddressId": emergency_address_id,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if end_user is not UNSET:
            field_dict["endUser"] = end_user

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan = check_create_residential_line_body_plan(d.pop("plan"))




        emergency_address_id = UUID(d.pop("emergencyAddressId"))




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        create_residential_line_body = cls(
            plan=plan,
            emergency_address_id=emergency_address_id,
            name=name,
            end_user=end_user,
        )


        create_residential_line_body.additional_properties = d
        return create_residential_line_body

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
