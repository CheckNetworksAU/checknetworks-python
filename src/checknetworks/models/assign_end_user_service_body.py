from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.assign_end_user_service_body_kind import AssignEndUserServiceBodyKind
from ..models.assign_end_user_service_body_kind import check_assign_end_user_service_body_kind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AssignEndUserServiceBody")



@_attrs_define
class AssignEndUserServiceBody:
    """ 
        Attributes:
            kind (AssignEndUserServiceBodyKind):
            reference (str): A data service's service reference, a trunk's or Residential Line's SIP username, or a number.
                Example: AVC000123456789.
            out_of_area_acknowledged (bool | Unset): `true` confirms that the end user has been given the out of area notice
                in writing and understands it. Needed when an Australian geographic number they are being given, on its own or
                on a trunk or line, belongs to another area than their address, or we could not place the address. Without it
                the call is a 422 on this field, with the notice in the message. Default: False.
     """

    kind: AssignEndUserServiceBodyKind
    reference: str
    out_of_area_acknowledged: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        reference = self.reference

        out_of_area_acknowledged = self.out_of_area_acknowledged


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "reference": reference,
        })
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_assign_end_user_service_body_kind(d.pop("kind"))




        reference = d.pop("reference")

        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        assign_end_user_service_body = cls(
            kind=kind,
            reference=reference,
            out_of_area_acknowledged=out_of_area_acknowledged,
        )


        assign_end_user_service_body.additional_properties = d
        return assign_end_user_service_body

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
