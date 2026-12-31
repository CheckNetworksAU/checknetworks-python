from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.safety_number_change_status import check_safety_number_change_status
from ..models.safety_number_change_status import SafetyNumberChangeStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SafetyNumberChange")



@_attrs_define
class SafetyNumberChange:
    """ A residential line's number changed for a safety reason. No charge is raised for it. The old number is released, and
    its billing stops.

        Attributes:
            status (SafetyNumberChangeStatus): `pending` while the new number is on order. `completed` once the new number
                is on the line. `failed` when no new number could be given: the line keeps its number, and our team is asked to
                finish the change.
            old_number (str): The number the line had, as E.164 digits. Example: 61755512345.
            new_number (None | str): The number the line has now. Null while it is on order. Example: 61755512399.
            number_order (None | UUID): The order for the new number, for `GET /numbers/orders/{id}`. Null when you sent
                `number`.
            release_error (None | str): Why the old number could not be released just then. The line has its new number, and
                the old one is still yours and still billed. Release it with `DELETE /numbers/{number}?unwelcomeCalls=true`.
                Null otherwise.
            requested_at (datetime.datetime):
     """

    status: SafetyNumberChangeStatus
    old_number: str
    new_number: None | str
    number_order: None | UUID
    release_error: None | str
    requested_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        old_number = self.old_number

        new_number: None | str
        new_number = self.new_number

        number_order: None | str
        if isinstance(self.number_order, UUID):
            number_order = str(self.number_order)
        else:
            number_order = self.number_order

        release_error: None | str
        release_error = self.release_error

        requested_at = self.requested_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "oldNumber": old_number,
            "newNumber": new_number,
            "numberOrder": number_order,
            "releaseError": release_error,
            "requestedAt": requested_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_safety_number_change_status(d.pop("status"))




        old_number = d.pop("oldNumber")

        def _parse_new_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_number = _parse_new_number(d.pop("newNumber"))


        def _parse_number_order(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                number_order_type_0 = UUID(data)



                return number_order_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        number_order = _parse_number_order(d.pop("numberOrder"))


        def _parse_release_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        release_error = _parse_release_error(d.pop("releaseError"))


        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        safety_number_change = cls(
            status=status,
            old_number=old_number,
            new_number=new_number,
            number_order=number_order,
            release_error=release_error,
            requested_at=requested_at,
        )


        safety_number_change.additional_properties = d
        return safety_number_change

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
