from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_plan_versions_item_status import check_retail_plan_versions_item_status
from ..models.retail_plan_versions_item_status import RetailPlanVersionsItemStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RetailPlanVersionsItem")



@_attrs_define
class RetailPlanVersionsItem:
    """ 
        Attributes:
            version_no (int | Unset):  Example: 1.
            status (RetailPlanVersionsItemStatus | Unset): `superseded` is a published version a later one has replaced from
                its effective date. It still prices calls made before then.
            effective_from (datetime.date | None | Unset): The date the version prices calls from. Null on a draft.
            published_at (datetime.datetime | None | Unset):
            destination_count (int | Unset):  Example: 312.
            notes (None | str | Unset): Where the version came from, such as the card it was copied from. Example: Generated
                from WS_BASE v3..
     """

    version_no: int | Unset = UNSET
    status: RetailPlanVersionsItemStatus | Unset = UNSET
    effective_from: datetime.date | None | Unset = UNSET
    published_at: datetime.datetime | None | Unset = UNSET
    destination_count: int | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version_no = self.version_no

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        effective_from: None | str | Unset
        if isinstance(self.effective_from, Unset):
            effective_from = UNSET
        elif isinstance(self.effective_from, datetime.date):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from

        published_at: None | str | Unset
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        elif isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        destination_count = self.destination_count

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if version_no is not UNSET:
            field_dict["versionNo"] = version_no
        if status is not UNSET:
            field_dict["status"] = status
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if published_at is not UNSET:
            field_dict["publishedAt"] = published_at
        if destination_count is not UNSET:
            field_dict["destinationCount"] = destination_count
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version_no = d.pop("versionNo", UNSET)

        _status = d.pop("status", UNSET)
        status: RetailPlanVersionsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_retail_plan_versions_item_status(_status)




        def _parse_effective_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.date.fromisoformat(data)



                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_from = _parse_effective_from(d.pop("effectiveFrom", UNSET))


        def _parse_published_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        published_at = _parse_published_at(d.pop("publishedAt", UNSET))


        destination_count = d.pop("destinationCount", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        retail_plan_versions_item = cls(
            version_no=version_no,
            status=status,
            effective_from=effective_from,
            published_at=published_at,
            destination_count=destination_count,
            notes=notes,
        )


        retail_plan_versions_item.additional_properties = d
        return retail_plan_versions_item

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
