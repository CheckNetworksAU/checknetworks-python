from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_order_service_type_0_state import check_colocation_order_service_type_0_state
from ..models.colocation_order_service_type_0_state import ColocationOrderServiceType0State
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ColocationOrderServiceType0")



@_attrs_define
class ColocationOrderServiceType0:
    """ The service the order became, or null until we fulfil it.

        Attributes:
            id (UUID): The service's id, as `GET /colocation/services/{id}` takes it.
            service_number (str):
            state (ColocationOrderServiceType0State):
     """

    id: UUID
    service_number: str
    state: ColocationOrderServiceType0State
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        service_number = self.service_number

        state: str = self.state


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceNumber": service_number,
            "state": state,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_number = d.pop("serviceNumber")

        state = check_colocation_order_service_type_0_state(d.pop("state"))




        colocation_order_service_type_0 = cls(
            id=id,
            service_number=service_number,
            state=state,
        )


        colocation_order_service_type_0.additional_properties = d
        return colocation_order_service_type_0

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
