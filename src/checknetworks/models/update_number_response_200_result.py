from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.did_number_route_type_type_1 import check_did_number_route_type_type_1
from ..models.did_number_route_type_type_1 import DidNumberRouteTypeType1
from ..models.did_number_route_type_type_2_type_1 import check_did_number_route_type_type_2_type_1
from ..models.did_number_route_type_type_2_type_1 import DidNumberRouteTypeType2Type1
from ..models.did_number_route_type_type_3_type_1 import check_did_number_route_type_type_3_type_1
from ..models.did_number_route_type_type_3_type_1 import DidNumberRouteTypeType3Type1
from ..models.did_number_status import check_did_number_status
from ..models.did_number_status import DidNumberStatus
from ..models.did_number_trunk_type_type_1 import check_did_number_trunk_type_type_1
from ..models.did_number_trunk_type_type_1 import DidNumberTrunkTypeType1
from ..models.did_number_trunk_type_type_2_type_1 import check_did_number_trunk_type_type_2_type_1
from ..models.did_number_trunk_type_type_2_type_1 import DidNumberTrunkTypeType2Type1
from ..models.did_number_trunk_type_type_3_type_1 import check_did_number_trunk_type_type_3_type_1
from ..models.did_number_trunk_type_type_3_type_1 import DidNumberTrunkTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.did_number_ipnd_type_0 import DidNumberIpndType0
  from ..models.did_number_routing_item import DidNumberRoutingItem
  from ..models.metadata import Metadata
  from ..models.sms_delivery import SmsDelivery
  from ..models.update_number_response_200_result_emergency_address_change import UpdateNumberResponse200ResultEmergencyAddressChange





T = TypeVar("T", bound="UpdateNumberResponse200Result")



@_attrs_define
class UpdateNumberResponse200Result:
    """ 
        Attributes:
            number (str): The E.164 formatted phone number. Example: 61299999999.
            description (None | str): A label or description for this number. Null when you have not set one.
            route_type (DidNumberRouteTypeType1 | DidNumberRouteTypeType2Type1 | DidNumberRouteTypeType3Type1 | None): How
                incoming calls to this number are routed first. It is the first step of `routing`. Null for unrouted numbers.
                `route_to_server` is not yet generally available.
            route_target (None | str): The target for the first route. It is a trunk's `sipUsername`, a Teams Direct Routing
                service's `label`, a Voice API application's `id`, a redirect number, a SIP URI, a fax email or a voicemail
                mailbox's first address. Null for disconnected, unrouted and composite routes.
            routing_steps (int): How many routes the number's chain has. That counts the first route and its failovers. 0
                for an unrouted number. Example: 1.
            has_advanced_routing (bool): True when the chain has a failover, or its first route is time of day or
                geographic. A `PATCH` with `routeType` on such a number answers `409` unless it sends `replaceRouting: true`.
            routing (list[DidNumberRoutingItem]): The whole routing chain, first route first, as the portal shows it. Send
                it back, changed, as `routing` on `PATCH /numbers/{number}`.
            fax_enabled (bool): Whether this number takes faxes. It is true while the number is on one of your fax plans
                (`faxPlanId`). Only such a number can be routed to `fax2email`.
            fax_plan_id (None | UUID): The `id` of the fax plan this number is on, from `GET /fax/plans`. Null when it is on
                none.
            sms_enabled (bool): Whether this number can send and receive SMS. That applies to a mobile number you hold.
            sms_delivery (None | SmsDelivery): Where this mobile number's inbound SMS are delivered. Null for any number
                that is not a mobile number.
            status (DidNumberStatus): `releasing` while we carry out a release. Once it is done the number is gone.
            emergency_address_id (None | UUID): The `id` of the emergency address this number is listed at (`GET /emergency-
                addresses`). Null until one is linked. A change to a number in use shows here once the register has been
                updated, a moment after the call. For a New Zealand 0800 or 0508 number it is the service address sent with its
                order, kept with the number and never given to emergency services, or null.
            ipnd (DidNumberIpndType0 | None): The last IPND record we sent for this number and what the IPND said about it.
                Null when we have sent none. The IPND record is the number's address. We upload it to the national database
                after the fact. It never changes how a call is routed or connected, and a call to 000 goes through whatever it
                says. A rejected record needs the emergency address fixed, so emergency services get the right one.
            port_out_code (None | str): A mobile number's port-out code from the carrier. Your end user gives it to their
                new provider to move the number away. It is an identifier, not a password. Null on a fixed number, or when the
                carrier has not given one. Example: MOB123456.
            end_user (None | str): The end user who holds this number, by its public number. It is the end user the number
                is tagged to, or else the end user of the trunk it is on. Null when the number is your own. Example: 100042.
            monthly_cost (None | str): Monthly recurring cost for this number as a decimal dollar amount, without GST. Null
                when no hosting product prices this number's category. That is not the same as free. Deprecated. Read
                `monthlyCostExGst`, `monthlyCostGst` and `monthlyCostIncGst` instead. Example: 4.95.
            currency (str): The currency for `monthlyCost`. Example: AUD.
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
            trunk_type (DidNumberTrunkTypeType1 | DidNumberTrunkTypeType2Type1 | DidNumberTrunkTypeType3Type1 | None |
                Unset): On a `trunk` route, where to find `routeTarget`. `trunk` is at `GET /trunks/{username}`.
                `residentialLine` is at `GET /residential-lines/{username}`. `teamsDirectRouting` is at `GET /teams-direct-
                routing/{label}`. Null on every other route.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            product_sku (None | str | Unset): The hosting product the number's type bills against. Your price for it is the
                row with this `productSku` on `GET /account/pricing`. Null when we have no hosting product for the type.
                Example: HOST_AU_GEOGRAPHIC.
            monthly_cost_ex_gst (None | str | Unset): The monthly cost without GST, as a decimal dollar amount. Null, with
                the other two, when nothing prices this number. Example: 4.95.
            monthly_cost_gst (None | str | Unset): The GST on the monthly cost. `0.00` on a GST-free account. Example: 0.50.
            monthly_cost_inc_gst (None | str | Unset): The monthly cost with GST. Example: 5.45.
            created_at (datetime.datetime | None | Unset): When the number was added to the account's stock, in UTC.
            updated_at (datetime.datetime | None | Unset): When the number last changed, in UTC.
            emergency_address_change (UpdateNumberResponse200ResultEmergencyAddressChange | Unset): Present when the request
                changed the emergency address of a number in use: the IPND record is updated shortly after, and
                `emergencyAddressId` shows the new address once it is.
     """

    number: str
    description: None | str
    route_type: DidNumberRouteTypeType1 | DidNumberRouteTypeType2Type1 | DidNumberRouteTypeType3Type1 | None
    route_target: None | str
    routing_steps: int
    has_advanced_routing: bool
    routing: list[DidNumberRoutingItem]
    fax_enabled: bool
    fax_plan_id: None | UUID
    sms_enabled: bool
    sms_delivery: None | SmsDelivery
    status: DidNumberStatus
    emergency_address_id: None | UUID
    ipnd: DidNumberIpndType0 | None
    port_out_code: None | str
    end_user: None | str
    monthly_cost: None | str
    currency: str
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    trunk_type: DidNumberTrunkTypeType1 | DidNumberTrunkTypeType2Type1 | DidNumberTrunkTypeType3Type1 | None | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    product_sku: None | str | Unset = UNSET
    monthly_cost_ex_gst: None | str | Unset = UNSET
    monthly_cost_gst: None | str | Unset = UNSET
    monthly_cost_inc_gst: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    emergency_address_change: UpdateNumberResponse200ResultEmergencyAddressChange | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.did_number_ipnd_type_0 import DidNumberIpndType0 # noqa: PLC0415
        from ..models.did_number_routing_item import DidNumberRoutingItem # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        from ..models.update_number_response_200_result_emergency_address_change import UpdateNumberResponse200ResultEmergencyAddressChange # noqa: PLC0415
        number = self.number

        description: None | str
        description = self.description

        route_type: None | str
        if isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        else:
            route_type = self.route_type

        route_target: None | str
        route_target = self.route_target

        routing_steps = self.routing_steps

        has_advanced_routing = self.has_advanced_routing

        routing = []
        for routing_item_data in self.routing:
            routing_item = routing_item_data.to_dict()
            routing.append(routing_item)



        fax_enabled = self.fax_enabled

        fax_plan_id: None | str
        if isinstance(self.fax_plan_id, UUID):
            fax_plan_id = str(self.fax_plan_id)
        else:
            fax_plan_id = self.fax_plan_id

        sms_enabled = self.sms_enabled

        sms_delivery: dict[str, Any] | None
        if isinstance(self.sms_delivery, SmsDelivery):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery

        status: str = self.status

        emergency_address_id: None | str
        if isinstance(self.emergency_address_id, UUID):
            emergency_address_id = str(self.emergency_address_id)
        else:
            emergency_address_id = self.emergency_address_id

        ipnd: dict[str, Any] | None
        if isinstance(self.ipnd, DidNumberIpndType0):
            ipnd = self.ipnd.to_dict()
        else:
            ipnd = self.ipnd

        port_out_code: None | str
        port_out_code = self.port_out_code

        end_user: None | str
        end_user = self.end_user

        monthly_cost: None | str
        monthly_cost = self.monthly_cost

        currency = self.currency

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        trunk_type: None | str | Unset
        if isinstance(self.trunk_type, Unset):
            trunk_type = UNSET
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        else:
            trunk_type = self.trunk_type

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        monthly_cost_ex_gst: None | str | Unset
        if isinstance(self.monthly_cost_ex_gst, Unset):
            monthly_cost_ex_gst = UNSET
        else:
            monthly_cost_ex_gst = self.monthly_cost_ex_gst

        monthly_cost_gst: None | str | Unset
        if isinstance(self.monthly_cost_gst, Unset):
            monthly_cost_gst = UNSET
        else:
            monthly_cost_gst = self.monthly_cost_gst

        monthly_cost_inc_gst: None | str | Unset
        if isinstance(self.monthly_cost_inc_gst, Unset):
            monthly_cost_inc_gst = UNSET
        else:
            monthly_cost_inc_gst = self.monthly_cost_inc_gst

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

        emergency_address_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emergency_address_change, Unset):
            emergency_address_change = self.emergency_address_change.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "description": description,
            "routeType": route_type,
            "routeTarget": route_target,
            "routingSteps": routing_steps,
            "hasAdvancedRouting": has_advanced_routing,
            "routing": routing,
            "faxEnabled": fax_enabled,
            "faxPlanId": fax_plan_id,
            "smsEnabled": sms_enabled,
            "smsDelivery": sms_delivery,
            "status": status,
            "emergencyAddressId": emergency_address_id,
            "ipnd": ipnd,
            "portOutCode": port_out_code,
            "endUser": end_user,
            "monthlyCost": monthly_cost,
            "currency": currency,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if trunk_type is not UNSET:
            field_dict["trunkType"] = trunk_type
        if brand is not UNSET:
            field_dict["brand"] = brand
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if monthly_cost_ex_gst is not UNSET:
            field_dict["monthlyCostExGst"] = monthly_cost_ex_gst
        if monthly_cost_gst is not UNSET:
            field_dict["monthlyCostGst"] = monthly_cost_gst
        if monthly_cost_inc_gst is not UNSET:
            field_dict["monthlyCostIncGst"] = monthly_cost_inc_gst
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if emergency_address_change is not UNSET:
            field_dict["emergencyAddressChange"] = emergency_address_change

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.did_number_ipnd_type_0 import DidNumberIpndType0 # noqa: PLC0415
        from ..models.did_number_routing_item import DidNumberRoutingItem # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        from ..models.update_number_response_200_result_emergency_address_change import UpdateNumberResponse200ResultEmergencyAddressChange # noqa: PLC0415
        d = dict(src_dict)
        number = d.pop("number")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))


        def _parse_route_type(data: object) -> DidNumberRouteTypeType1 | DidNumberRouteTypeType2Type1 | DidNumberRouteTypeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_1 = check_did_number_route_type_type_1(data)



                return route_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_2_type_1 = check_did_number_route_type_type_2_type_1(data)



                return route_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_3_type_1 = check_did_number_route_type_type_3_type_1(data)



                return route_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DidNumberRouteTypeType1 | DidNumberRouteTypeType2Type1 | DidNumberRouteTypeType3Type1 | None, data)

        route_type = _parse_route_type(d.pop("routeType"))


        def _parse_route_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        route_target = _parse_route_target(d.pop("routeTarget"))


        routing_steps = d.pop("routingSteps")

        has_advanced_routing = d.pop("hasAdvancedRouting")

        routing = []
        _routing = d.pop("routing")
        for routing_item_data in (_routing):
            routing_item = DidNumberRoutingItem.from_dict(routing_item_data)



            routing.append(routing_item)


        fax_enabled = d.pop("faxEnabled")

        def _parse_fax_plan_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fax_plan_id_type_0 = UUID(data)



                return fax_plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        fax_plan_id = _parse_fax_plan_id(d.pop("faxPlanId"))


        sms_enabled = d.pop("smsEnabled")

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


        status = check_did_number_status(d.pop("status"))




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


        def _parse_ipnd(data: object) -> DidNumberIpndType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ipnd_type_0 = DidNumberIpndType0.from_dict(data)



                return ipnd_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DidNumberIpndType0 | None, data)

        ipnd = _parse_ipnd(d.pop("ipnd"))


        def _parse_port_out_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        port_out_code = _parse_port_out_code(d.pop("portOutCode"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_monthly_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_cost = _parse_monthly_cost(d.pop("monthlyCost"))


        currency = d.pop("currency")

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




        def _parse_trunk_type(data: object) -> DidNumberTrunkTypeType1 | DidNumberTrunkTypeType2Type1 | DidNumberTrunkTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_1 = check_did_number_trunk_type_type_1(data)



                return trunk_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_2_type_1 = check_did_number_trunk_type_type_2_type_1(data)



                return trunk_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_3_type_1 = check_did_number_trunk_type_type_3_type_1(data)



                return trunk_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DidNumberTrunkTypeType1 | DidNumberTrunkTypeType2Type1 | DidNumberTrunkTypeType3Type1 | None | Unset, data)

        trunk_type = _parse_trunk_type(d.pop("trunkType", UNSET))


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


        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_monthly_cost_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_cost_ex_gst = _parse_monthly_cost_ex_gst(d.pop("monthlyCostExGst", UNSET))


        def _parse_monthly_cost_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_cost_gst = _parse_monthly_cost_gst(d.pop("monthlyCostGst", UNSET))


        def _parse_monthly_cost_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_cost_inc_gst = _parse_monthly_cost_inc_gst(d.pop("monthlyCostIncGst", UNSET))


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


        _emergency_address_change = d.pop("emergencyAddressChange", UNSET)
        emergency_address_change: UpdateNumberResponse200ResultEmergencyAddressChange | Unset
        if isinstance(_emergency_address_change,  Unset):
            emergency_address_change = UNSET
        else:
            emergency_address_change = UpdateNumberResponse200ResultEmergencyAddressChange.from_dict(_emergency_address_change)




        update_number_response_200_result = cls(
            number=number,
            description=description,
            route_type=route_type,
            route_target=route_target,
            routing_steps=routing_steps,
            has_advanced_routing=has_advanced_routing,
            routing=routing,
            fax_enabled=fax_enabled,
            fax_plan_id=fax_plan_id,
            sms_enabled=sms_enabled,
            sms_delivery=sms_delivery,
            status=status,
            emergency_address_id=emergency_address_id,
            ipnd=ipnd,
            port_out_code=port_out_code,
            end_user=end_user,
            monthly_cost=monthly_cost,
            currency=currency,
            external_ref=external_ref,
            metadata=metadata,
            trunk_type=trunk_type,
            brand=brand,
            product_sku=product_sku,
            monthly_cost_ex_gst=monthly_cost_ex_gst,
            monthly_cost_gst=monthly_cost_gst,
            monthly_cost_inc_gst=monthly_cost_inc_gst,
            created_at=created_at,
            updated_at=updated_at,
            emergency_address_change=emergency_address_change,
        )


        update_number_response_200_result.additional_properties = d
        return update_number_response_200_result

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
