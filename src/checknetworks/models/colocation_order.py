from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_order_status import check_colocation_order_status
from ..models.colocation_order_status import ColocationOrderStatus
from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_order_service_type_0 import ColocationOrderServiceType0
  from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0
  from ..models.metadata import Metadata





T = TypeVar("T", bound="ColocationOrder")



@_attrs_define
class ColocationOrder:
    """ A colocation order. We assign the rack and rack units, and the service then appears on `GET /colocation/services`.
    `service` names it once the order is fulfilled.

        Attributes:
            id (UUID):
            status (ColocationOrderStatus):
            site (ColocationSiteReferenceType0 | None): The site, by its code.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            requested_power_amps (int | None):
            notes (None | str):
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str): The end user the order is for, by number, or null. A label for your own records only:
                nothing is billed to the end user for it. Example: 100042.
            service (ColocationOrderServiceType0 | None): The service the order became, or null until we fulfil it.
            fulfilled_at (datetime.datetime | None):
            cancelled_at (datetime.datetime | None):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    status: ColocationOrderStatus
    site: ColocationSiteReferenceType0 | None
    sell_unit: ColocationSellUnit
    requested_power_amps: int | None
    notes: None | str
    external_ref: None | str
    metadata: Metadata
    end_user: None | str
    service: ColocationOrderServiceType0 | None
    fulfilled_at: datetime.datetime | None
    cancelled_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_order_service_type_0 import ColocationOrderServiceType0 # noqa: PLC0415
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        status: str = self.status

        site: dict[str, Any] | None
        if isinstance(self.site, ColocationSiteReferenceType0):
            site = self.site.to_dict()
        else:
            site = self.site

        sell_unit: str = self.sell_unit

        requested_power_amps: int | None
        requested_power_amps = self.requested_power_amps

        notes: None | str
        notes = self.notes

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        end_user: None | str
        end_user = self.end_user

        service: dict[str, Any] | None
        if isinstance(self.service, ColocationOrderServiceType0):
            service = self.service.to_dict()
        else:
            service = self.service

        fulfilled_at: None | str
        if isinstance(self.fulfilled_at, datetime.datetime):
            fulfilled_at = self.fulfilled_at.isoformat()
        else:
            fulfilled_at = self.fulfilled_at

        cancelled_at: None | str
        if isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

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
            "status": status,
            "site": site,
            "sellUnit": sell_unit,
            "requestedPowerAmps": requested_power_amps,
            "notes": notes,
            "externalRef": external_ref,
            "metadata": metadata,
            "endUser": end_user,
            "service": service,
            "fulfilledAt": fulfilled_at,
            "cancelledAt": cancelled_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_order_service_type_0 import ColocationOrderServiceType0 # noqa: PLC0415
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_colocation_order_status(d.pop("status"))




        def _parse_site(data: object) -> ColocationSiteReferenceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_colocation_site_reference_type_0 = ColocationSiteReferenceType0.from_dict(data)



                return componentsschemas_colocation_site_reference_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ColocationSiteReferenceType0 | None, data)

        site = _parse_site(d.pop("site"))


        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_requested_power_amps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        requested_power_amps = _parse_requested_power_amps(d.pop("requestedPowerAmps"))


        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_service(data: object) -> ColocationOrderServiceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_type_0 = ColocationOrderServiceType0.from_dict(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ColocationOrderServiceType0 | None, data)

        service = _parse_service(d.pop("service"))


        def _parse_fulfilled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fulfilled_at_type_0 = datetime.datetime.fromisoformat(data)



                return fulfilled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        fulfilled_at = _parse_fulfilled_at(d.pop("fulfilledAt"))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt"))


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


        colocation_order = cls(
            id=id,
            status=status,
            site=site,
            sell_unit=sell_unit,
            requested_power_amps=requested_power_amps,
            notes=notes,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            service=service,
            fulfilled_at=fulfilled_at,
            cancelled_at=cancelled_at,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        colocation_order.additional_properties = d
        return colocation_order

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
