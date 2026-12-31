from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.occupancy_document_document_type import check_occupancy_document_document_type
from ..models.occupancy_document_document_type import OccupancyDocumentDocumentType
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="OccupancyDocument")



@_attrs_define
class OccupancyDocument:
    """ A proof of occupancy you uploaded: what was sent, and the order that used it. The file itself is kept privately with
    us and never served back.

        Attributes:
            id (UUID): What an order takes as `occupancyDocumentId`.
            name (str): The file's name, as it was sent. Example: lease-unit-4.pdf.
            size_bytes (int):
            mime_type (str):  Example: application/pdf.
            document_type (OccupancyDocumentDocumentType): Which accepted proof it is.
            occupancy_date (datetime.date): The date it says occupancy starts. No order connects before it.
            name_on_document (str): The name it is in.
            supporting_name (None | str): The second file's name, for a pair, or null. Example: water-bill.pdf.
            used (bool): Whether an order has used it. Each document is used once.
            order_id (None | str): The order that used it, or null.
            created_at (datetime.datetime):
     """

    id: UUID
    name: str
    size_bytes: int
    mime_type: str
    document_type: OccupancyDocumentDocumentType
    occupancy_date: datetime.date
    name_on_document: str
    supporting_name: None | str
    used: bool
    order_id: None | str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        size_bytes = self.size_bytes

        mime_type = self.mime_type

        document_type: str = self.document_type

        occupancy_date = self.occupancy_date.isoformat()

        name_on_document = self.name_on_document

        supporting_name: None | str
        supporting_name = self.supporting_name

        used = self.used

        order_id: None | str
        order_id = self.order_id

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "sizeBytes": size_bytes,
            "mimeType": mime_type,
            "documentType": document_type,
            "occupancyDate": occupancy_date,
            "nameOnDocument": name_on_document,
            "supportingName": supporting_name,
            "used": used,
            "orderId": order_id,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        size_bytes = d.pop("sizeBytes")

        mime_type = d.pop("mimeType")

        document_type = check_occupancy_document_document_type(d.pop("documentType"))




        occupancy_date = datetime.date.fromisoformat(d.pop("occupancyDate"))




        name_on_document = d.pop("nameOnDocument")

        def _parse_supporting_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        supporting_name = _parse_supporting_name(d.pop("supportingName"))


        used = d.pop("used")

        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("orderId"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        occupancy_document = cls(
            id=id,
            name=name,
            size_bytes=size_bytes,
            mime_type=mime_type,
            document_type=document_type,
            occupancy_date=occupancy_date,
            name_on_document=name_on_document,
            supporting_name=supporting_name,
            used=used,
            order_id=order_id,
            created_at=created_at,
        )


        occupancy_document.additional_properties = d
        return occupancy_document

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
