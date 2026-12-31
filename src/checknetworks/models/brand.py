from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.brand_status import BrandStatus
from ..models.brand_status import check_brand_status
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="Brand")



@_attrs_define
class Brand:
    """ One of the brands you sell under.

        Attributes:
            id (UUID): The brand's id. The `brand` parameter and field take it on every other call. Example:
                0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            name (str):  Example: Riverside Broadband.
            status (BrandStatus): Where the brand is up to. A `closed` brand can be read, and nothing on it can be changed.
            suspended (bool): Whether we have suspended the brand.
            created_at (datetime.datetime | None):
            closed_at (datetime.datetime | None): When the brand closed, or null while it is open.
     """

    id: UUID
    name: str
    status: BrandStatus
    suspended: bool
    created_at: datetime.datetime | None
    closed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        status: str = self.status

        suspended = self.suspended

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        closed_at: None | str
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "status": status,
            "suspended": suspended,
            "createdAt": created_at,
            "closedAt": closed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        status = check_brand_status(d.pop("status"))




        suspended = d.pop("suspended")

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_closed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        closed_at = _parse_closed_at(d.pop("closedAt"))


        brand = cls(
            id=id,
            name=name,
            status=status,
            suspended=suspended,
            created_at=created_at,
            closed_at=closed_at,
        )


        brand.additional_properties = d
        return brand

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
