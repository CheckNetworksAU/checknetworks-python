from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fax_plan_kind import check_fax_plan_kind
from ..models.fax_plan_kind import FaxPlanKind
from ..models.fax_plan_status import check_fax_plan_status
from ..models.fax_plan_status import FaxPlanStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.fax_plan_addresses import FaxPlanAddresses
  from ..models.get_fax_plan_response_200_result_this_month import GetFaxPlanResponse200ResultThisMonth
  from ..models.metadata import Metadata





T = TypeVar("T", bound="GetFaxPlanResponse200Result")



@_attrs_define
class GetFaxPlanResponse200Result:
    """ 
        Attributes:
            id (UUID | Unset): The plan's ID. Example: 9b2f6c1e-3a47-4d0b-8a55-2f0d6f6f2c11.
            kind (FaxPlanKind | Unset): `bundle` is the Fax Bundle. It has one number, with pages included in the monthly
                fee. `service` is the fax service. It has any number of numbers, a monthly fee for each, and a charge for each
                page sent.
            name (None | str | Unset): Your own name for the plan, up to 100 characters, so you can tell plans apart and
                match them to an account. Null when it has none, and the portal then shows its kind. Set it when you order the
                plan or with `PATCH /fax/plans/{planId}`. Example: Head office faxes.
            product_sku (str | Unset): The product the plan's monthly fee bills against. Your price for it is the row with
                this `productSku` on `GET /account/pricing`. Example: BUND_FAX_BUNDLE.
            pages_product_sku (str | Unset): The product pages sent are charged under, its row on `GET /account/pricing`. On
                a Fax Bundle the pages are included. Example: BUND_EMAIL2FAX.
            status (FaxPlanStatus | Unset):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The number of the end user the plan is for, or null when it is your own. Example:
                100245.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            numbers (list[str] | Unset): The numbers on the plan now, as E.164 digits. Example: ['61299990001'].
            addresses (FaxPlanAddresses | Unset): The email addresses the plan works through. To send a fax, an authorised
                sender emails the document to the destination fax number at `sendToDomain`. A fax received on one of the plan's
                numbers is emailed to that number's `emails`. Nothing here is set on the plan itself: it comes from your fax
                domain, the plan's sender addresses and each number's routing.
            opened_on (datetime.date | Unset):
            closed_on (datetime.date | None | Unset):
            created_at (datetime.datetime | None | Unset): When the plan was opened, in UTC.
            updated_at (datetime.datetime | None | Unset): When the plan last changed, in UTC.
            this_month (GetFaxPlanResponse200ResultThisMonth | Unset):
     """

    id: UUID | Unset = UNSET
    kind: FaxPlanKind | Unset = UNSET
    name: None | str | Unset = UNSET
    product_sku: str | Unset = UNSET
    pages_product_sku: str | Unset = UNSET
    status: FaxPlanStatus | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    numbers: list[str] | Unset = UNSET
    addresses: FaxPlanAddresses | Unset = UNSET
    opened_on: datetime.date | Unset = UNSET
    closed_on: datetime.date | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    this_month: GetFaxPlanResponse200ResultThisMonth | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fax_plan_addresses import FaxPlanAddresses # noqa: PLC0415
        from ..models.get_fax_plan_response_200_result_this_month import GetFaxPlanResponse200ResultThisMonth # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        product_sku = self.product_sku

        pages_product_sku = self.pages_product_sku

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        numbers: list[str] | Unset = UNSET
        if not isinstance(self.numbers, Unset):
            numbers = self.numbers



        addresses: dict[str, Any] | Unset = UNSET
        if not isinstance(self.addresses, Unset):
            addresses = self.addresses.to_dict()

        opened_on: str | Unset = UNSET
        if not isinstance(self.opened_on, Unset):
            opened_on = self.opened_on.isoformat()

        closed_on: None | str | Unset
        if isinstance(self.closed_on, Unset):
            closed_on = UNSET
        elif isinstance(self.closed_on, datetime.date):
            closed_on = self.closed_on.isoformat()
        else:
            closed_on = self.closed_on

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        this_month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.this_month, Unset):
            this_month = self.this_month.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if pages_product_sku is not UNSET:
            field_dict["pagesProductSku"] = pages_product_sku
        if status is not UNSET:
            field_dict["status"] = status
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if numbers is not UNSET:
            field_dict["numbers"] = numbers
        if addresses is not UNSET:
            field_dict["addresses"] = addresses
        if opened_on is not UNSET:
            field_dict["openedOn"] = opened_on
        if closed_on is not UNSET:
            field_dict["closedOn"] = closed_on
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if this_month is not UNSET:
            field_dict["thisMonth"] = this_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fax_plan_addresses import FaxPlanAddresses # noqa: PLC0415
        from ..models.get_fax_plan_response_200_result_this_month import GetFaxPlanResponse200ResultThisMonth # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _kind = d.pop("kind", UNSET)
        kind: FaxPlanKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_fax_plan_kind(_kind)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        product_sku = d.pop("productSku", UNSET)

        pages_product_sku = d.pop("pagesProductSku", UNSET)

        _status = d.pop("status", UNSET)
        status: FaxPlanStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_fax_plan_status(_status)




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


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        numbers = cast(list[str], d.pop("numbers", UNSET))


        _addresses = d.pop("addresses", UNSET)
        addresses: FaxPlanAddresses | Unset
        if isinstance(_addresses,  Unset):
            addresses = UNSET
        else:
            addresses = FaxPlanAddresses.from_dict(_addresses)




        _opened_on = d.pop("openedOn", UNSET)
        opened_on: datetime.date | Unset
        if isinstance(_opened_on,  Unset):
            opened_on = UNSET
        else:
            opened_on = datetime.date.fromisoformat(_opened_on)




        def _parse_closed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_on_type_0 = datetime.date.fromisoformat(data)



                return closed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        closed_on = _parse_closed_on(d.pop("closedOn", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _this_month = d.pop("thisMonth", UNSET)
        this_month: GetFaxPlanResponse200ResultThisMonth | Unset
        if isinstance(_this_month,  Unset):
            this_month = UNSET
        else:
            this_month = GetFaxPlanResponse200ResultThisMonth.from_dict(_this_month)




        get_fax_plan_response_200_result = cls(
            id=id,
            kind=kind,
            name=name,
            product_sku=product_sku,
            pages_product_sku=pages_product_sku,
            status=status,
            brand=brand,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            numbers=numbers,
            addresses=addresses,
            opened_on=opened_on,
            closed_on=closed_on,
            created_at=created_at,
            updated_at=updated_at,
            this_month=this_month,
        )


        get_fax_plan_response_200_result.additional_properties = d
        return get_fax_plan_response_200_result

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
