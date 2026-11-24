from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.reason_code import ReasonCode
  from ..models.related_entity import RelatedEntity





T = TypeVar("T", bound="CreateAppointmentResponse")



@_attrs_define
class CreateAppointmentResponse:
    """ 
        Attributes:
            id (str | Unset): NBN Appointment ID
            href (str | Unset): Link to get appointment details from NBN
            external_id (str | Unset): RSP Reference ID provided in the request
            status (str | Unset): The status of the appointment
            reason_code (ReasonCode | Unset):
            related_entity (list[RelatedEntity] | Unset): Related Entities for this Appointment
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    external_id: str | Unset = UNSET
    status: str | Unset = UNSET
    reason_code: ReasonCode | Unset = UNSET
    related_entity: list[RelatedEntity] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        id = self.id

        href = self.href

        external_id = self.external_id

        status = self.status

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        related_entity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.related_entity, Unset):
            related_entity = []
            for related_entity_item_data in self.related_entity:
                related_entity_item = related_entity_item_data.to_dict()
                related_entity.append(related_entity_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if status is not UNSET:
            field_dict["status"] = status
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if related_entity is not UNSET:
            field_dict["relatedEntity"] = related_entity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        external_id = d.pop("externalId", UNSET)

        status = d.pop("status", UNSET)

        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = ReasonCode.from_dict(_reason_code)




        _related_entity = d.pop("relatedEntity", UNSET)
        related_entity: list[RelatedEntity] | Unset = UNSET
        if _related_entity is not UNSET:
            related_entity = []
            for related_entity_item_data in _related_entity:
                related_entity_item = RelatedEntity.from_dict(related_entity_item_data)



                related_entity.append(related_entity_item)


        create_appointment_response = cls(
            id=id,
            href=href,
            external_id=external_id,
            status=status,
            reason_code=reason_code,
            related_entity=related_entity,
        )


        create_appointment_response.additional_properties = d
        return create_appointment_response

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
