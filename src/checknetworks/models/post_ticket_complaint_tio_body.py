from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostTicketComplaintTioBody")



@_attrs_define
class PostTicketComplaintTioBody:
    """ 
        Attributes:
            reference (str): The TIO's case reference. Example: TIO-2026-00123.
            referred_on (datetime.date | None | Unset): The day the TIO told you, which the deadline counts from. Today
                if you leave it out. Not in the future, and not before the
                complaint was received.
                 Example: 2026-12-22.
     """

    reference: str
    referred_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        referred_on: None | str | Unset
        if isinstance(self.referred_on, Unset):
            referred_on = UNSET
        elif isinstance(self.referred_on, datetime.date):
            referred_on = self.referred_on.isoformat()
        else:
            referred_on = self.referred_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
        })
        if referred_on is not UNSET:
            field_dict["referredOn"] = referred_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference")

        def _parse_referred_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                referred_on_type_0 = datetime.date.fromisoformat(data)



                return referred_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        referred_on = _parse_referred_on(d.pop("referredOn", UNSET))


        post_ticket_complaint_tio_body = cls(
            reference=reference,
            referred_on=referred_on,
        )


        post_ticket_complaint_tio_body.additional_properties = d
        return post_ticket_complaint_tio_body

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
