from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_number_body_disconnect_response_type_1 import check_update_number_body_disconnect_response_type_1
from ..models.update_number_body_disconnect_response_type_1 import UpdateNumberBodyDisconnectResponseType1
from ..models.update_number_body_disconnect_response_type_2_type_1 import check_update_number_body_disconnect_response_type_2_type_1
from ..models.update_number_body_disconnect_response_type_2_type_1 import UpdateNumberBodyDisconnectResponseType2Type1
from ..models.update_number_body_disconnect_response_type_3_type_1 import check_update_number_body_disconnect_response_type_3_type_1
from ..models.update_number_body_disconnect_response_type_3_type_1 import UpdateNumberBodyDisconnectResponseType3Type1
from ..models.update_number_body_route_type import check_update_number_body_route_type
from ..models.update_number_body_route_type import UpdateNumberBodyRouteType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.number_routing_step import NumberRoutingStep
  from ..models.res_line_resolution import ResLineResolution
  from ..models.sip_agent_type_0 import SipAgentType0
  from ..models.update_number_body_sms_delivery import UpdateNumberBodySmsDelivery
  from ..models.voicemail_box_type_0 import VoicemailBoxType0





T = TypeVar("T", bound="UpdateNumberBody")



@_attrs_define
class UpdateNumberBody:
    """ 
        Attributes:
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
            description (None | str | Unset): A label or description for this number, up to 80 characters. Null or empty
                clears it.
            route_type (UpdateNumberBodyRouteType | Unset): How incoming calls to this number should be routed, as one
                route.
            route_target (None | str | Unset): The target for the route, interpreted per `routeType` (see above). Omit it,
                or send null, for `disconnected`. A `redirect` to 000, 112, 106 or 111, in any form, is a `422`, "Calls can’t be
                diverted to an emergency number."
            disconnect_response (None | Unset | UpdateNumberBodyDisconnectResponseType1 |
                UpdateNumberBodyDisconnectResponseType2Type1 | UpdateNumberBodyDisconnectResponseType3Type1): For `routeType`
                `disconnected`, what the caller hears. Defaults to `hangup` when omitted or null.
            voicemail_box (None | Unset | VoicemailBoxType0): The mailbox a `voicemail` route records to, on your account.
                Each message is emailed, with its recording, to every address in `emails`, and sends `voice.voicemail.received`
                with the number as `serviceId`. Null on every other route type. Sent with a route that already records to a
                mailbox, it changes that mailbox: leave `emails` out to keep the addresses, and `pin` out to keep the PIN. A new
                mailbox needs `emails`.
            sip_agent (None | SipAgentType0 | Unset): How an `ai_agent` route reaches your AI agent. `routeTarget` is the
                agent's SIP address. TLS and SRTP are on unless you send them as false, and transfers are off unless you send
                `allowTransfers` as true. The login is only for an agent that asks for one. Null on every other route type.
            replace_routing (bool | Unset): Send `true` with `routeType` to replace a chain of more than one route with the
                single route. Without it, such a number answers `409`.
            routing (list[NumberRoutingStep] | Unset): The whole routing chain, first route first. Replaces the number's
                chain.
            emergency_address_id (UUID | Unset): List the number at another of your emergency addresses. An Australian
                number needs one before it can be routed, so send it with the first `routeType` on a spare number.
            out_of_area_acknowledged (bool | Unset): `true` confirms that the customer has been given the out of area notice
                in writing and understands it. Needed when `emergencyAddressId` gives an Australian geographic number its first
                address, or another one, and that address is outside the number's area, or we could not place it. Without it the
                change is a 422 on this field, with the notice in the message. We do not ask again for the same customer at the
                same address. A number you ported in never needs it. Default: False.
            sms_delivery (UpdateNumberBodySmsDelivery | Unset): Where this mobile number's inbound SMS are delivered (see
                above).
            res_line_resolutions (list[ResLineResolution] | Unset): One choice for each Res Line the route would leave with
                no number, as a `409` `res_line_needs_number` names them.
     """

    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    description: None | str | Unset = UNSET
    route_type: UpdateNumberBodyRouteType | Unset = UNSET
    route_target: None | str | Unset = UNSET
    disconnect_response: None | Unset | UpdateNumberBodyDisconnectResponseType1 | UpdateNumberBodyDisconnectResponseType2Type1 | UpdateNumberBodyDisconnectResponseType3Type1 = UNSET
    voicemail_box: None | Unset | VoicemailBoxType0 = UNSET
    sip_agent: None | SipAgentType0 | Unset = UNSET
    replace_routing: bool | Unset = UNSET
    routing: list[NumberRoutingStep] | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    out_of_area_acknowledged: bool | Unset = False
    sms_delivery: UpdateNumberBodySmsDelivery | Unset = UNSET
    res_line_resolutions: list[ResLineResolution] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.number_routing_step import NumberRoutingStep # noqa: PLC0415
        from ..models.res_line_resolution import ResLineResolution # noqa: PLC0415
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.update_number_body_sms_delivery import UpdateNumberBodySmsDelivery # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        route_type: str | Unset = UNSET
        if not isinstance(self.route_type, Unset):
            route_type = self.route_type


        route_target: None | str | Unset
        if isinstance(self.route_target, Unset):
            route_target = UNSET
        else:
            route_target = self.route_target

        disconnect_response: None | str | Unset
        if isinstance(self.disconnect_response, Unset):
            disconnect_response = UNSET
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        else:
            disconnect_response = self.disconnect_response

        voicemail_box: dict[str, Any] | None | Unset
        if isinstance(self.voicemail_box, Unset):
            voicemail_box = UNSET
        elif isinstance(self.voicemail_box, VoicemailBoxType0):
            voicemail_box = self.voicemail_box.to_dict()
        else:
            voicemail_box = self.voicemail_box

        sip_agent: dict[str, Any] | None | Unset
        if isinstance(self.sip_agent, Unset):
            sip_agent = UNSET
        elif isinstance(self.sip_agent, SipAgentType0):
            sip_agent = self.sip_agent.to_dict()
        else:
            sip_agent = self.sip_agent

        replace_routing = self.replace_routing

        routing: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.routing, Unset):
            routing = []
            for routing_item_data in self.routing:
                routing_item = routing_item_data.to_dict()
                routing.append(routing_item)



        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)

        out_of_area_acknowledged = self.out_of_area_acknowledged

        sms_delivery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sms_delivery, Unset):
            sms_delivery = self.sms_delivery.to_dict()

        res_line_resolutions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.res_line_resolutions, Unset):
            res_line_resolutions = []
            for res_line_resolutions_item_data in self.res_line_resolutions:
                res_line_resolutions_item = res_line_resolutions_item_data.to_dict()
                res_line_resolutions.append(res_line_resolutions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if description is not UNSET:
            field_dict["description"] = description
        if route_type is not UNSET:
            field_dict["routeType"] = route_type
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if disconnect_response is not UNSET:
            field_dict["disconnectResponse"] = disconnect_response
        if voicemail_box is not UNSET:
            field_dict["voicemailBox"] = voicemail_box
        if sip_agent is not UNSET:
            field_dict["sipAgent"] = sip_agent
        if replace_routing is not UNSET:
            field_dict["replaceRouting"] = replace_routing
        if routing is not UNSET:
            field_dict["routing"] = routing
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged
        if sms_delivery is not UNSET:
            field_dict["smsDelivery"] = sms_delivery
        if res_line_resolutions is not UNSET:
            field_dict["resLineResolutions"] = res_line_resolutions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.number_routing_step import NumberRoutingStep # noqa: PLC0415
        from ..models.res_line_resolution import ResLineResolution # noqa: PLC0415
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.update_number_body_sms_delivery import UpdateNumberBodySmsDelivery # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
        d = dict(src_dict)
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


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _route_type = d.pop("routeType", UNSET)
        route_type: UpdateNumberBodyRouteType | Unset
        if isinstance(_route_type,  Unset):
            route_type = UNSET
        else:
            route_type = check_update_number_body_route_type(_route_type)




        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        def _parse_disconnect_response(data: object) -> None | Unset | UpdateNumberBodyDisconnectResponseType1 | UpdateNumberBodyDisconnectResponseType2Type1 | UpdateNumberBodyDisconnectResponseType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_1 = check_update_number_body_disconnect_response_type_1(data)



                return disconnect_response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_2_type_1 = check_update_number_body_disconnect_response_type_2_type_1(data)



                return disconnect_response_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_3_type_1 = check_update_number_body_disconnect_response_type_3_type_1(data)



                return disconnect_response_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateNumberBodyDisconnectResponseType1 | UpdateNumberBodyDisconnectResponseType2Type1 | UpdateNumberBodyDisconnectResponseType3Type1, data)

        disconnect_response = _parse_disconnect_response(d.pop("disconnectResponse", UNSET))


        def _parse_voicemail_box(data: object) -> None | Unset | VoicemailBoxType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_voicemail_box_type_0 = VoicemailBoxType0.from_dict(data)



                return componentsschemas_voicemail_box_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VoicemailBoxType0, data)

        voicemail_box = _parse_voicemail_box(d.pop("voicemailBox", UNSET))


        def _parse_sip_agent(data: object) -> None | SipAgentType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sip_agent_type_0 = SipAgentType0.from_dict(data)



                return componentsschemas_sip_agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipAgentType0 | Unset, data)

        sip_agent = _parse_sip_agent(d.pop("sipAgent", UNSET))


        replace_routing = d.pop("replaceRouting", UNSET)

        _routing = d.pop("routing", UNSET)
        routing: list[NumberRoutingStep] | Unset = UNSET
        if _routing is not UNSET:
            routing = []
            for routing_item_data in _routing:
                routing_item = NumberRoutingStep.from_dict(routing_item_data)



                routing.append(routing_item)


        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        _sms_delivery = d.pop("smsDelivery", UNSET)
        sms_delivery: UpdateNumberBodySmsDelivery | Unset
        if isinstance(_sms_delivery,  Unset):
            sms_delivery = UNSET
        else:
            sms_delivery = UpdateNumberBodySmsDelivery.from_dict(_sms_delivery)




        _res_line_resolutions = d.pop("resLineResolutions", UNSET)
        res_line_resolutions: list[ResLineResolution] | Unset = UNSET
        if _res_line_resolutions is not UNSET:
            res_line_resolutions = []
            for res_line_resolutions_item_data in _res_line_resolutions:
                res_line_resolutions_item = ResLineResolution.from_dict(res_line_resolutions_item_data)



                res_line_resolutions.append(res_line_resolutions_item)


        update_number_body = cls(
            external_ref=external_ref,
            metadata=metadata,
            description=description,
            route_type=route_type,
            route_target=route_target,
            disconnect_response=disconnect_response,
            voicemail_box=voicemail_box,
            sip_agent=sip_agent,
            replace_routing=replace_routing,
            routing=routing,
            emergency_address_id=emergency_address_id,
            out_of_area_acknowledged=out_of_area_acknowledged,
            sms_delivery=sms_delivery,
            res_line_resolutions=res_line_resolutions,
        )


        update_number_body.additional_properties = d
        return update_number_body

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
