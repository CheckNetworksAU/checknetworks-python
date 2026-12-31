from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bundle_status import BundleStatus
from ..models.bundle_status import check_bundle_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.bundle_draft_removal_type_0 import BundleDraftRemovalType0
  from ..models.bundle_item import BundleItem
  from ..models.bundle_total_type_0 import BundleTotalType0





T = TypeVar("T", bound="Bundle")



@_attrs_define
class Bundle:
    """ A bundle of data orders, numbers and a voice trunk, ordered together in sequence. It matches the portal's Bundles
    page.

        Attributes:
            id (UUID):
            href (str):
            reference (str): The bundle's reference, as the portal shows it.
            title (None | str):
            status (BundleStatus): `draft` until something in it has been sent, `inProgress` while its items run, then
                `completed` or `cancelled`.
            submitted (bool): Whether it has been submitted. A submitted bundle takes nothing more and is not rearranged.
                The items that wait are released as the items before them complete.
            submitted_at (datetime.datetime | None):
            send_at (datetime.datetime | None): The time the bundle's submit holds it for. Its draft data orders, number
                orders and trunk are all sent then. Null when it holds nothing.
            blocked_reason (None | str): Why the bundle could not move on at its last attempt, or null.
            end_user (None | str): The end user the bundle is for, by its public number, or null.
            total (BundleTotalType0 | None): The running total of the bundle's draft data orders at today's prices, as the
                portal's bundle page shows it. It adds up each draft's `price`. A draft with no plan yet, or one your prices do
                not cover, is counted in `unpricedDrafts` and left out of the sum. Number orders and the trunk are not in it.
                Null for a key without `billing:read`.
            draft_removal (BundleDraftRemovalType0 | None): The first date one of the bundle's drafts is removed if you do
                not check it out. It also says whether Keep (`POST /bundles/{id}/keep`) can still keep any of them. Each item's
                `draftRemoval` has its own date. Null when none of its drafts is removed.
            items (list[BundleItem]):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    href: str
    reference: str
    title: None | str
    status: BundleStatus
    submitted: bool
    submitted_at: datetime.datetime | None
    send_at: datetime.datetime | None
    blocked_reason: None | str
    end_user: None | str
    total: BundleTotalType0 | None
    draft_removal: BundleDraftRemovalType0 | None
    items: list[BundleItem]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bundle_draft_removal_type_0 import BundleDraftRemovalType0 # noqa: PLC0415
        from ..models.bundle_item import BundleItem # noqa: PLC0415
        from ..models.bundle_total_type_0 import BundleTotalType0 # noqa: PLC0415
        id = str(self.id)

        href = self.href

        reference = self.reference

        title: None | str
        title = self.title

        status: str = self.status

        submitted = self.submitted

        submitted_at: None | str
        if isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        send_at: None | str
        if isinstance(self.send_at, datetime.datetime):
            send_at = self.send_at.isoformat()
        else:
            send_at = self.send_at

        blocked_reason: None | str
        blocked_reason = self.blocked_reason

        end_user: None | str
        end_user = self.end_user

        total: dict[str, Any] | None
        if isinstance(self.total, BundleTotalType0):
            total = self.total.to_dict()
        else:
            total = self.total

        draft_removal: dict[str, Any] | None
        if isinstance(self.draft_removal, BundleDraftRemovalType0):
            draft_removal = self.draft_removal.to_dict()
        else:
            draft_removal = self.draft_removal

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "reference": reference,
            "title": title,
            "status": status,
            "submitted": submitted,
            "submittedAt": submitted_at,
            "sendAt": send_at,
            "blockedReason": blocked_reason,
            "endUser": end_user,
            "total": total,
            "draftRemoval": draft_removal,
            "items": items,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bundle_draft_removal_type_0 import BundleDraftRemovalType0 # noqa: PLC0415
        from ..models.bundle_item import BundleItem # noqa: PLC0415
        from ..models.bundle_total_type_0 import BundleTotalType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        href = d.pop("href")

        reference = d.pop("reference")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        status = check_bundle_status(d.pop("status"))




        submitted = d.pop("submitted")

        def _parse_submitted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = datetime.datetime.fromisoformat(data)



                return submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        submitted_at = _parse_submitted_at(d.pop("submittedAt"))


        def _parse_send_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_at_type_0 = datetime.datetime.fromisoformat(data)



                return send_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        send_at = _parse_send_at(d.pop("sendAt"))


        def _parse_blocked_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        blocked_reason = _parse_blocked_reason(d.pop("blockedReason"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_total(data: object) -> BundleTotalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                total_type_0 = BundleTotalType0.from_dict(data)



                return total_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BundleTotalType0 | None, data)

        total = _parse_total(d.pop("total"))


        def _parse_draft_removal(data: object) -> BundleDraftRemovalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_removal_type_0 = BundleDraftRemovalType0.from_dict(data)



                return draft_removal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BundleDraftRemovalType0 | None, data)

        draft_removal = _parse_draft_removal(d.pop("draftRemoval"))


        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = BundleItem.from_dict(items_item_data)



            items.append(items_item)


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        bundle = cls(
            id=id,
            href=href,
            reference=reference,
            title=title,
            status=status,
            submitted=submitted,
            submitted_at=submitted_at,
            send_at=send_at,
            blocked_reason=blocked_reason,
            end_user=end_user,
            total=total,
            draft_removal=draft_removal,
            items=items,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        bundle.additional_properties = d
        return bundle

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
