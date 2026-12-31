from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_number_body_block_size import check_order_number_body_block_size
from ..models.order_number_body_block_size import OrderNumberBodyBlockSize
from ..models.order_number_body_route_type import check_order_number_body_route_type
from ..models.order_number_body_route_type import OrderNumberBodyRouteType
from ..models.order_number_body_type import check_order_number_body_type
from ..models.order_number_body_type import OrderNumberBodyType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.sms_choice_input_type_0 import SmsChoiceInputType0





T = TypeVar("T", bound="OrderNumberBody")



@_attrs_define
class OrderNumberBody:
    """ 
        Attributes:
            type_ (OrderNumberBodyType): The number type. It is an Australian geographic, mobile, 1300 or 1800 number, or a
                New Zealand geographic, mobile or 0800 number. 13 and premium numbers are by request through your account
                manager.
            szu (str | Unset): The numbering area, required for `fixed` and `nz_geographic`. Example: Brisbane.
            block_size (OrderNumberBodyBlockSize | Unset): Consecutive numbers to order. Blocks are for geographic types
                only. Default: 1.
            hold_id (str | Unset): A hold from `POST /numbers/holds`, for a single number, or the `error.holdId` of an order
                that took an offered number but could not be placed, for the same area and block size. A hold that has run out
                answers `422` with the code `hold_expired`.
            offer_id (str | Unset): An `offer` from `GET /numbers/available` for the same area and block size. Not with
                `holdId`, and not in a bundle.
            spare (bool | Unset): Keep the numbers on no service, routed to Disconnected. Leave `trunk`,
                `emergencyAddressId` and `routeType` out. Not in a bundle. Default: False.
            trunk (str | Unset): The `sipUsername` of the trunk the numbers go on. Required unless `spare`. In a `bundle`,
                you can send the `id` of a trunk drafted in the same bundle. The numbers go on that trunk once it is set up, and
                they always start after it. Example: acme-main.
            emergency_address_id (UUID | Unset): The emergency address the numbers are listed at, of the numbers' own
                country: an `AU` address for Australian numbers, an `NZ` one for New Zealand landline and mobile numbers.
                Required unless `spare`. A New Zealand 0800 or 0508 number needs none, as it is never the number an emergency
                call comes from. If you send one for it, of either country, we keep it with the number as its service address.
                It is never given to emergency services.
            route_type (OrderNumberBodyRouteType | Unset): Where calls go. `trunk` sends them to the trunk. `redirect`
                forwards them to a number. `sip_address` sends them to a SIP address. You set time of day, geographic routes and
                failovers on the number once it is live. A Res Line always has a number that rings it, so its first number must
                be `trunk`. Sending `redirect` or `sip_address` is a `422` on a line with no number ringing it and none on order
                to ring it. Default: 'trunk'.
            route_target (str | Unset): The forward number, or a `sip:`/`sips:` URI that is not a private address. A forward
                to 000, 112, 106 or 111, in any form, is a `422`, "Calls can’t be diverted to an emergency number."
            sms_delivery (None | SmsChoiceInputType0 | Unset): Where a mobile number's inbound SMS go once it is live, with
                the fields and rules of `smsDelivery` on `PATCH /numbers/{number}`. We check it now, keep it, and set it on the
                number when it is live. Left out, or `method: null`, messages are received and stored but not forwarded. For
                Australian mobile numbers only: a method for any other number is a `422`.
            bundle (UUID | Unset): The bundle to add the order to.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            end_user (str | Unset): The end user the numbers are for, by its public number. Each number the order allocates
                is tagged to them. A spare order takes one too. A trunk or Residential Line that belongs to another end user is
                a 422 on `endUser`. So is a number that is not one of your end users, or an archived one. Example: 100042.
            out_of_area_acknowledged (bool | Unset): `true` confirms that the customer has been given the out of area notice
                in writing and understands it: calls to the number will be charged as if they were in the number's area, and
                they may not be able to port it. Needed for a `fixed` order when `emergencyAddressId`, or the end user's own
                address on a spare order, is outside `szu`, or we could not place it. Without it the order is a 422 on this
                field, with the notice in the message, and nothing is ordered. A spare order with no `endUser` never needs it.
                Default: False.
     """

    type_: OrderNumberBodyType
    szu: str | Unset = UNSET
    block_size: OrderNumberBodyBlockSize | Unset = 1
    hold_id: str | Unset = UNSET
    offer_id: str | Unset = UNSET
    spare: bool | Unset = False
    trunk: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    route_type: OrderNumberBodyRouteType | Unset = 'trunk'
    route_target: str | Unset = UNSET
    sms_delivery: None | SmsChoiceInputType0 | Unset = UNSET
    bundle: UUID | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    end_user: str | Unset = UNSET
    out_of_area_acknowledged: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        type_: str = self.type_

        szu = self.szu

        block_size: int | Unset = UNSET
        if not isinstance(self.block_size, Unset):
            block_size = self.block_size


        hold_id = self.hold_id

        offer_id = self.offer_id

        spare = self.spare

        trunk = self.trunk

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)

        route_type: str | Unset = UNSET
        if not isinstance(self.route_type, Unset):
            route_type = self.route_type


        route_target = self.route_target

        sms_delivery: dict[str, Any] | None | Unset
        if isinstance(self.sms_delivery, Unset):
            sms_delivery = UNSET
        elif isinstance(self.sms_delivery, SmsChoiceInputType0):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery

        bundle: str | Unset = UNSET
        if not isinstance(self.bundle, Unset):
            bundle = str(self.bundle)

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        end_user = self.end_user

        out_of_area_acknowledged = self.out_of_area_acknowledged


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if szu is not UNSET:
            field_dict["szu"] = szu
        if block_size is not UNSET:
            field_dict["blockSize"] = block_size
        if hold_id is not UNSET:
            field_dict["holdId"] = hold_id
        if offer_id is not UNSET:
            field_dict["offerId"] = offer_id
        if spare is not UNSET:
            field_dict["spare"] = spare
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if route_type is not UNSET:
            field_dict["routeType"] = route_type
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if sms_delivery is not UNSET:
            field_dict["smsDelivery"] = sms_delivery
        if bundle is not UNSET:
            field_dict["bundle"] = bundle
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        d = dict(src_dict)
        type_ = check_order_number_body_type(d.pop("type"))




        szu = d.pop("szu", UNSET)

        _block_size = d.pop("blockSize", UNSET)
        block_size: OrderNumberBodyBlockSize | Unset
        if isinstance(_block_size,  Unset):
            block_size = UNSET
        else:
            block_size = check_order_number_body_block_size(_block_size)




        hold_id = d.pop("holdId", UNSET)

        offer_id = d.pop("offerId", UNSET)

        spare = d.pop("spare", UNSET)

        trunk = d.pop("trunk", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        _route_type = d.pop("routeType", UNSET)
        route_type: OrderNumberBodyRouteType | Unset
        if isinstance(_route_type,  Unset):
            route_type = UNSET
        else:
            route_type = check_order_number_body_route_type(_route_type)




        route_target = d.pop("routeTarget", UNSET)

        def _parse_sms_delivery(data: object) -> None | SmsChoiceInputType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sms_choice_input_type_0 = SmsChoiceInputType0.from_dict(data)



                return componentsschemas_sms_choice_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0 | Unset, data)

        sms_delivery = _parse_sms_delivery(d.pop("smsDelivery", UNSET))


        _bundle = d.pop("bundle", UNSET)
        bundle: UUID | Unset
        if isinstance(_bundle,  Unset):
            bundle = UNSET
        else:
            bundle = UUID(_bundle)




        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        end_user = d.pop("endUser", UNSET)

        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        order_number_body = cls(
            type_=type_,
            szu=szu,
            block_size=block_size,
            hold_id=hold_id,
            offer_id=offer_id,
            spare=spare,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            route_type=route_type,
            route_target=route_target,
            sms_delivery=sms_delivery,
            bundle=bundle,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            out_of_area_acknowledged=out_of_area_acknowledged,
        )


        order_number_body.additional_properties = d
        return order_number_body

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
