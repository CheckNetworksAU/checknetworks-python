from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_order_block_size import check_number_order_block_size
from ..models.number_order_block_size import NumberOrderBlockSize
from ..models.number_order_route_type import check_number_order_route_type
from ..models.number_order_route_type import NumberOrderRouteType
from ..models.number_order_status import check_number_order_status
from ..models.number_order_status import NumberOrderStatus
from ..models.number_order_type import check_number_order_type
from ..models.number_order_type import NumberOrderType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.number_order_numbers_item import NumberOrderNumbersItem
  from ..models.sms_delivery import SmsDelivery





T = TypeVar("T", bound="NumberOrder")



@_attrs_define
class NumberOrder:
    """ A number order. We accept an order before it is done. It starts `pending`. We allocate and route the numbers in the
    background, usually within a minute. The order then ends `completed` with its numbers, or `failed` with `error`. An
    order inside a bundle is a `draft`, holding nothing, until the bundle is released.

        Attributes:
            id (UUID): The order's id, for `GET /numbers/orders/{id}`.
            status (NumberOrderStatus): `draft` is in a bundle, waiting for the bundle to be released. `pending` is being
                set up. `completed` means the numbers are yours, listed in `numbers`. `failed` means nothing was allocated, and
                `error` says why. `cancelled` means the order was taken out of its bundle, or the bundle was abandoned.
            type_ (NumberOrderType): The number type ordered.
            szu (None | str): The numbering area of a geographic order; null for other types. Example: Brisbane.
            block_size (NumberOrderBlockSize): How many consecutive numbers the order is for.
            spare (bool): True when you ordered the numbers spare. They are on no trunk and route to Disconnected until you
                set their route.
            trunk (None | str): The `sipUsername` of the trunk the numbers go on. Null for a spare order. Example: acme-
                main.
            emergency_address_id (None | UUID): The emergency address the numbers are listed at; null for a spare order. For
                a New Zealand 0800 or 0508 number, the service address sent with the order, kept but never given to emergency
                services, or null.
            route_type (NumberOrderRouteType): Where the order said calls go. `trunk` rings the trunk. `redirect` forwards
                to `routeTarget`. `sip_address` sends to a SIP URI. A spare order is `disconnected`.
            route_target (None | str): The trunk's `sipUsername`, the forward number or the SIP URI; null when spare.
            sms_delivery (None | SmsDelivery): Where a `mobile` order said inbound SMS go once the number is live. From then
                on, `GET /numbers/{number}` has the number's own. Null for any other type.
            bundle (None | UUID): The bundle the order is in, when it was placed in one.
            end_user (None | str): The end user the numbers are for, by its public number: the one the order named in
                `endUser`, else the trunk's. Null when they are your own. Example: 100042.
            external_ref (None | str): The `externalRef` you placed the order with. The number takes it once it is
                allocated. Null when the order had none. Example: CRM-NUM-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            error (None | str): Why a `failed` order failed, or why a `cancelled` one was cancelled. Null otherwise.
                Example: No complete block of 10 numbers (e.g. X0–X9) is available..
            numbers (list[NumberOrderNumbersItem]): The numbers allocated, once `completed`, each with the route it has now.
                Empty until then.
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    status: NumberOrderStatus
    type_: NumberOrderType
    szu: None | str
    block_size: NumberOrderBlockSize
    spare: bool
    trunk: None | str
    emergency_address_id: None | UUID
    route_type: NumberOrderRouteType
    route_target: None | str
    sms_delivery: None | SmsDelivery
    bundle: None | UUID
    end_user: None | str
    external_ref: None | str
    metadata: Metadata
    error: None | str
    numbers: list[NumberOrderNumbersItem]
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.number_order_numbers_item import NumberOrderNumbersItem # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        id = str(self.id)

        status: str = self.status

        type_: str = self.type_

        szu: None | str
        szu = self.szu

        block_size: int = self.block_size

        spare = self.spare

        trunk: None | str
        trunk = self.trunk

        emergency_address_id: None | str
        if isinstance(self.emergency_address_id, UUID):
            emergency_address_id = str(self.emergency_address_id)
        else:
            emergency_address_id = self.emergency_address_id

        route_type: str = self.route_type

        route_target: None | str
        route_target = self.route_target

        sms_delivery: dict[str, Any] | None
        if isinstance(self.sms_delivery, SmsDelivery):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery

        bundle: None | str
        if isinstance(self.bundle, UUID):
            bundle = str(self.bundle)
        else:
            bundle = self.bundle

        end_user: None | str
        end_user = self.end_user

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        error: None | str
        error = self.error

        numbers = []
        for numbers_item_data in self.numbers:
            numbers_item = numbers_item_data.to_dict()
            numbers.append(numbers_item)



        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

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
            "type": type_,
            "szu": szu,
            "blockSize": block_size,
            "spare": spare,
            "trunk": trunk,
            "emergencyAddressId": emergency_address_id,
            "routeType": route_type,
            "routeTarget": route_target,
            "smsDelivery": sms_delivery,
            "bundle": bundle,
            "endUser": end_user,
            "externalRef": external_ref,
            "metadata": metadata,
            "error": error,
            "numbers": numbers,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.number_order_numbers_item import NumberOrderNumbersItem # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_number_order_status(d.pop("status"))




        type_ = check_number_order_type(d.pop("type"))




        def _parse_szu(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        szu = _parse_szu(d.pop("szu"))


        block_size = check_number_order_block_size(d.pop("blockSize"))




        spare = d.pop("spare")

        def _parse_trunk(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trunk = _parse_trunk(d.pop("trunk"))


        def _parse_emergency_address_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emergency_address_id_type_0 = UUID(data)



                return emergency_address_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        emergency_address_id = _parse_emergency_address_id(d.pop("emergencyAddressId"))


        route_type = check_number_order_route_type(d.pop("routeType"))




        def _parse_route_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        route_target = _parse_route_target(d.pop("routeTarget"))


        def _parse_sms_delivery(data: object) -> None | SmsDelivery:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sms_delivery_type_0 = SmsDelivery.from_dict(data)



                return sms_delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDelivery, data)

        sms_delivery = _parse_sms_delivery(d.pop("smsDelivery"))


        def _parse_bundle(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bundle_type_0 = UUID(data)



                return bundle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        bundle = _parse_bundle(d.pop("bundle"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))


        numbers = []
        _numbers = d.pop("numbers")
        for numbers_item_data in (_numbers):
            numbers_item = NumberOrderNumbersItem.from_dict(numbers_item_data)



            numbers.append(numbers_item)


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


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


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


        number_order = cls(
            id=id,
            status=status,
            type_=type_,
            szu=szu,
            block_size=block_size,
            spare=spare,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            route_type=route_type,
            route_target=route_target,
            sms_delivery=sms_delivery,
            bundle=bundle,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            error=error,
            numbers=numbers,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        number_order.additional_properties = d
        return number_order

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
