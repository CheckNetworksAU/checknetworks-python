from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_waiting_on_type_1 import check_port_waiting_on_type_1
from ..models.port_waiting_on_type_1 import PortWaitingOnType1
from ..models.port_waiting_on_type_2_type_1 import check_port_waiting_on_type_2_type_1
from ..models.port_waiting_on_type_2_type_1 import PortWaitingOnType2Type1
from ..models.port_waiting_on_type_3_type_1 import check_port_waiting_on_type_3_type_1
from ..models.port_waiting_on_type_3_type_1 import PortWaitingOnType3Type1
from ..models.webhook_order_event_data_direction import check_webhook_order_event_data_direction
from ..models.webhook_order_event_data_direction import WebhookOrderEventDataDirection
from ..models.webhook_order_event_data_enterprise_ethernet_step import check_webhook_order_event_data_enterprise_ethernet_step
from ..models.webhook_order_event_data_enterprise_ethernet_step import WebhookOrderEventDataEnterpriseEthernetStep
from ..models.webhook_order_event_data_from import check_webhook_order_event_data_from
from ..models.webhook_order_event_data_from import WebhookOrderEventDataFrom
from ..models.webhook_order_event_data_order_type import check_webhook_order_event_data_order_type
from ..models.webhook_order_event_data_order_type import WebhookOrderEventDataOrderType
from ..models.webhook_order_event_data_outcome_type_1 import check_webhook_order_event_data_outcome_type_1
from ..models.webhook_order_event_data_outcome_type_1 import WebhookOrderEventDataOutcomeType1
from ..models.webhook_order_event_data_outcome_type_2_type_1 import check_webhook_order_event_data_outcome_type_2_type_1
from ..models.webhook_order_event_data_outcome_type_2_type_1 import WebhookOrderEventDataOutcomeType2Type1
from ..models.webhook_order_event_data_outcome_type_3_type_1 import check_webhook_order_event_data_outcome_type_3_type_1
from ..models.webhook_order_event_data_outcome_type_3_type_1 import WebhookOrderEventDataOutcomeType3Type1
from ..models.webhook_order_event_data_to import check_webhook_order_event_data_to
from ..models.webhook_order_event_data_to import WebhookOrderEventDataTo
from ..models.webhook_order_event_data_trunk_type_type_1 import check_webhook_order_event_data_trunk_type_type_1
from ..models.webhook_order_event_data_trunk_type_type_1 import WebhookOrderEventDataTrunkTypeType1
from ..models.webhook_order_event_data_trunk_type_type_2_type_1 import check_webhook_order_event_data_trunk_type_type_2_type_1
from ..models.webhook_order_event_data_trunk_type_type_2_type_1 import WebhookOrderEventDataTrunkTypeType2Type1
from ..models.webhook_order_event_data_trunk_type_type_3_type_1 import check_webhook_order_event_data_trunk_type_type_3_type_1
from ..models.webhook_order_event_data_trunk_type_type_3_type_1 import WebhookOrderEventDataTrunkTypeType3Type1
from ..models.webhook_order_event_data_type import check_webhook_order_event_data_type
from ..models.webhook_order_event_data_type import WebhookOrderEventDataType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.port_step import PortStep





T = TypeVar("T", bound="WebhookOrderEventData")



@_attrs_define
class WebhookOrderEventData:
    """ 
        Attributes:
            order_id (str | Unset): The order's id, matching `/data/orders` and `/data/orders/{orderId}`. Example:
                OPO000123456.
            from_ (WebhookOrderEventDataFrom | Unset): The previous published status. Null when the order had not been
                published before. A draft order is not visible on `/data/orders`, so its first event has no `from`.
            to (WebhookOrderEventDataTo | Unset):
            outcome (None | Unset | WebhookOrderEventDataOutcomeType1 | WebhookOrderEventDataOutcomeType2Type1 |
                WebhookOrderEventDataOutcomeType3Type1): How the order ended. Null while it is still in progress. `to` is
                `Failed` for three different endings, and this field tells them apart. `Rejected` means the carrier refused the
                order. `Cancelled` means it was cancelled, by you, by us or by the carrier. `Failed` means we could not place
                it. It is always one of these words, never the carrier's text. `statusReason` says why. On a `numberPort`,
                `Rejected` means the port was rejected and `Completed` means it finished, in or out.
            type_ (WebhookOrderEventDataType | Unset): What a `data` order is for, the same as `type` on `/data/orders`.
                `Modify` is a speed change. Absent on a `numberPort`.
            status_reason (None | str | Unset): Why the order failed. Present only when `to` is `Failed`. On a `numberPort`,
                why it was rejected, withdrawn or cancelled.
            port_reference (None | str | Unset): On a `numberPort`, the port's own reference, as `GET /ports/{reference}`
                takes it. Absent on other order types. Example: LNP-7K2M9Q.
            step (PortStep | Unset): A port state as the port webhooks name it.
            previous_step (None | PortStep | Unset): On a `numberPort`, the step before this event. The same as `step` when
                the event is a moved cutover (`scheduledFor` changed).
            waiting_on (None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1 | Unset): Who the port
                is waiting on now, so you can tell whether to act or wait. `wholesaler` is you, for example with a verification
                code to enter. `us` means we work the next step. `losingCarrier` is the carrier the numbers are leaving, on a
                port-in. `gainingCarrier` is the carrier taking the number, on a port-out. Null once the port has finished. See
                `PortState` for the party each state waits on. Example: wholesaler.
            scheduled_for (datetime.datetime | None | Unset): On a `numberPort`, the booked cutover, once there is one. On a
                port-out it is the agreed date.
            port_out_response_code (None | str | Unset): On a port `out`, the industry response code we gave the gaining
                carrier. `000` means approved. Any other code says why it was refused. Example: 000.
            order_type (WebhookOrderEventDataOrderType | Unset): What kind of order this is. `data` is a carrier
                connect/disconnect order on `/data/orders`. `numberPort` is a number moving between carriers. See `numbers`. A
                port OUT reaching `Completed` means the numbers have left you. `enterpriseEthernet` is an order placed on a
                quote with `POST /nbn/enterprise-ethernet/orders`, whose `orderId` `GET /nbn/enterprise-
                ethernet/orders/{orderId}` reads. Default: 'data'.
            enterprise_ethernet_step (WebhookOrderEventDataEnterpriseEthernetStep | Unset): On an `enterpriseEthernet`
                order, the step this event is for. Ours are `submitted`, `accepted`, `rejected`, `placed` (we have placed it
                with the carrier), `completed` and `cancelled`; the rest are the carrier's. Absent on other order types.
            quote_id (str | Unset): On an `enterpriseEthernet` order, the quote it was placed on. Absent on other order
                types. Example: EEQ-0003442570.
            direction (WebhookOrderEventDataDirection | Unset): Which way a `numberPort` is moving the numbers. `in` brings
                them onto your account; `out` takes them off it. Present on `numberPort` only.

                **Read this together with `to`.** On an `out` port, `Completed` means the numbers have LEFT you. That is the
                opposite of what `Completed` means on every other order. Branch on `direction`, not on the fact that something
                finished.
            network (None | str | Unset): The carrier delivering the order. Null on a `numberPort`. A port has a losing
                carrier and a gaining one, and naming either as "the network" would be wrong half the time. See `losingCarrier`
                and `gainingCarrier`. Example: opticomm.
            losing_carrier (None | str | Unset): Who the numbers are moving FROM, on a `numberPort`. On a port `in` this is
                the customer's previous provider; on a port `out` it is us. Null when we hold no name for them. Example:
                Telstra.
            gaining_carrier (None | str | Unset): Who the numbers are moving TO, on a `numberPort`. On a port `in` this is
                us. On a port `out` it is **null**. We buy wholesale rather than porting as a carrier, so the receiving carrier
                reaches us by email and is not recorded. Null means we do not know it. It does not mean there isn't one.
                Example: Check Networks.
            order_reference (None | str | Unset): Your own reference, as supplied when the order was placed.
            sales_reference (None | str | Unset): The same value as `orderReference`, under the name your own reference has
                on trunks, numbers and services (`externalRef`).
            external_ref (None | str | Unset): On a `data` order, your own reference for the service, as you gave it in
                `externalRef` when you placed the order, or as the service holds it now. On a `numberPort`, the port's own
                `externalRef`, as you gave it in `POST /ports`. Null when there is none. Example: CRM-SVC-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str | Unset): The end user's number. On a `data` order, as `/data/orders` gives it. On a
                `numberPort`, the end user the port named in `endUser`, else the end user of its trunk or Residential Line. Null
                when there is none. Example: 100042.
            trunk (None | str | Unset): On a `numberPort`, the `sipUsername` of the trunk or Residential Line the numbers
                land on, or on a port `out` the one they leave from. Null when there is none. Absent on other order types.
                Example: trunk123456.
            trunk_type (None | Unset | WebhookOrderEventDataTrunkTypeType1 | WebhookOrderEventDataTrunkTypeType2Type1 |
                WebhookOrderEventDataTrunkTypeType3Type1): On a `numberPort`, whether `trunk` is a trunk, a Residential Line or
                a Teams Direct Routing service, so you know whether to read it at `/trunks/{username}`, `/residential-
                lines/{username}` or `/teams-direct-routing/{label}`. Absent on other order types.
            service_id (None | str | Unset): The service the order produced, once one exists. Null until the carrier has
                allocated it. Expect it to be populated by the time the order reaches `Completed`. On a `numberPort`, the same
                as `trunk`: the trunk or Residential Line the port is for.
            numbers (list[str] | Unset): The numbers on a `numberPort`, in E.164. Absent on other order types. Example:
                ['61755512345'].
     """

    order_id: str | Unset = UNSET
    from_: WebhookOrderEventDataFrom | Unset = UNSET
    to: WebhookOrderEventDataTo | Unset = UNSET
    outcome: None | Unset | WebhookOrderEventDataOutcomeType1 | WebhookOrderEventDataOutcomeType2Type1 | WebhookOrderEventDataOutcomeType3Type1 = UNSET
    type_: WebhookOrderEventDataType | Unset = UNSET
    status_reason: None | str | Unset = UNSET
    port_reference: None | str | Unset = UNSET
    step: PortStep | Unset = UNSET
    previous_step: None | PortStep | Unset = UNSET
    waiting_on: None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1 | Unset = UNSET
    scheduled_for: datetime.datetime | None | Unset = UNSET
    port_out_response_code: None | str | Unset = UNSET
    order_type: WebhookOrderEventDataOrderType | Unset = 'data'
    enterprise_ethernet_step: WebhookOrderEventDataEnterpriseEthernetStep | Unset = UNSET
    quote_id: str | Unset = UNSET
    direction: WebhookOrderEventDataDirection | Unset = UNSET
    network: None | str | Unset = UNSET
    losing_carrier: None | str | Unset = UNSET
    gaining_carrier: None | str | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    sales_reference: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    trunk_type: None | Unset | WebhookOrderEventDataTrunkTypeType1 | WebhookOrderEventDataTrunkTypeType2Type1 | WebhookOrderEventDataTrunkTypeType3Type1 = UNSET
    service_id: None | str | Unset = UNSET
    numbers: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_step import PortStep # noqa: PLC0415
        order_id = self.order_id

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_


        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to


        outcome: None | str | Unset
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        port_reference: None | str | Unset
        if isinstance(self.port_reference, Unset):
            port_reference = UNSET
        else:
            port_reference = self.port_reference

        step: dict[str, Any] | Unset = UNSET
        if not isinstance(self.step, Unset):
            step = self.step.to_dict()

        previous_step: dict[str, Any] | None | Unset
        if isinstance(self.previous_step, Unset):
            previous_step = UNSET
        elif isinstance(self.previous_step, PortStep):
            previous_step = self.previous_step.to_dict()
        else:
            previous_step = self.previous_step

        waiting_on: None | str | Unset
        if isinstance(self.waiting_on, Unset):
            waiting_on = UNSET
        elif isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        elif isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        elif isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        else:
            waiting_on = self.waiting_on

        scheduled_for: None | str | Unset
        if isinstance(self.scheduled_for, Unset):
            scheduled_for = UNSET
        elif isinstance(self.scheduled_for, datetime.datetime):
            scheduled_for = self.scheduled_for.isoformat()
        else:
            scheduled_for = self.scheduled_for

        port_out_response_code: None | str | Unset
        if isinstance(self.port_out_response_code, Unset):
            port_out_response_code = UNSET
        else:
            port_out_response_code = self.port_out_response_code

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        enterprise_ethernet_step: str | Unset = UNSET
        if not isinstance(self.enterprise_ethernet_step, Unset):
            enterprise_ethernet_step = self.enterprise_ethernet_step


        quote_id = self.quote_id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        network: None | str | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

        losing_carrier: None | str | Unset
        if isinstance(self.losing_carrier, Unset):
            losing_carrier = UNSET
        else:
            losing_carrier = self.losing_carrier

        gaining_carrier: None | str | Unset
        if isinstance(self.gaining_carrier, Unset):
            gaining_carrier = UNSET
        else:
            gaining_carrier = self.gaining_carrier

        order_reference: None | str | Unset
        if isinstance(self.order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = self.order_reference

        sales_reference: None | str | Unset
        if isinstance(self.sales_reference, Unset):
            sales_reference = UNSET
        else:
            sales_reference = self.sales_reference

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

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

        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        numbers: list[str] | Unset = UNSET
        if not isinstance(self.numbers, Unset):
            numbers = self.numbers




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if port_reference is not UNSET:
            field_dict["portReference"] = port_reference
        if step is not UNSET:
            field_dict["step"] = step
        if previous_step is not UNSET:
            field_dict["previousStep"] = previous_step
        if waiting_on is not UNSET:
            field_dict["waitingOn"] = waiting_on
        if scheduled_for is not UNSET:
            field_dict["scheduledFor"] = scheduled_for
        if port_out_response_code is not UNSET:
            field_dict["portOutResponseCode"] = port_out_response_code
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if enterprise_ethernet_step is not UNSET:
            field_dict["enterpriseEthernetStep"] = enterprise_ethernet_step
        if quote_id is not UNSET:
            field_dict["quoteId"] = quote_id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if network is not UNSET:
            field_dict["network"] = network
        if losing_carrier is not UNSET:
            field_dict["losingCarrier"] = losing_carrier
        if gaining_carrier is not UNSET:
            field_dict["gainingCarrier"] = gaining_carrier
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if sales_reference is not UNSET:
            field_dict["salesReference"] = sales_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if trunk_type is not UNSET:
            field_dict["trunkType"] = trunk_type
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if numbers is not UNSET:
            field_dict["numbers"] = numbers

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_step import PortStep # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("orderId", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: WebhookOrderEventDataFrom | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = check_webhook_order_event_data_from(_from_)




        _to = d.pop("to", UNSET)
        to: WebhookOrderEventDataTo | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = check_webhook_order_event_data_to(_to)




        def _parse_outcome(data: object) -> None | Unset | WebhookOrderEventDataOutcomeType1 | WebhookOrderEventDataOutcomeType2Type1 | WebhookOrderEventDataOutcomeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_webhook_order_event_data_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_webhook_order_event_data_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_webhook_order_event_data_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookOrderEventDataOutcomeType1 | WebhookOrderEventDataOutcomeType2Type1 | WebhookOrderEventDataOutcomeType3Type1, data)

        outcome = _parse_outcome(d.pop("outcome", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: WebhookOrderEventDataType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_order_event_data_type(_type_)




        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_reason = _parse_status_reason(d.pop("statusReason", UNSET))


        def _parse_port_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port_reference = _parse_port_reference(d.pop("portReference", UNSET))


        _step = d.pop("step", UNSET)
        step: PortStep | Unset
        if isinstance(_step,  Unset):
            step = UNSET
        else:
            step = PortStep.from_dict(_step)




        def _parse_previous_step(data: object) -> None | PortStep | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                previous_step_type_0 = PortStep.from_dict(data)



                return previous_step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortStep | Unset, data)

        previous_step = _parse_previous_step(d.pop("previousStep", UNSET))


        def _parse_waiting_on(data: object) -> None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_port_waiting_on_type_1 = check_port_waiting_on_type_1(data)



                return componentsschemas_port_waiting_on_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_port_waiting_on_type_2_type_1 = check_port_waiting_on_type_2_type_1(data)



                return componentsschemas_port_waiting_on_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_port_waiting_on_type_3_type_1 = check_port_waiting_on_type_3_type_1(data)



                return componentsschemas_port_waiting_on_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1 | Unset, data)

        waiting_on = _parse_waiting_on(d.pop("waitingOn", UNSET))


        def _parse_scheduled_for(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_for_type_0 = datetime.datetime.fromisoformat(data)



                return scheduled_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_for = _parse_scheduled_for(d.pop("scheduledFor", UNSET))


        def _parse_port_out_response_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port_out_response_code = _parse_port_out_response_code(d.pop("portOutResponseCode", UNSET))


        _order_type = d.pop("orderType", UNSET)
        order_type: WebhookOrderEventDataOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_webhook_order_event_data_order_type(_order_type)




        _enterprise_ethernet_step = d.pop("enterpriseEthernetStep", UNSET)
        enterprise_ethernet_step: WebhookOrderEventDataEnterpriseEthernetStep | Unset
        if isinstance(_enterprise_ethernet_step,  Unset):
            enterprise_ethernet_step = UNSET
        else:
            enterprise_ethernet_step = check_webhook_order_event_data_enterprise_ethernet_step(_enterprise_ethernet_step)




        quote_id = d.pop("quoteId", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: WebhookOrderEventDataDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_webhook_order_event_data_direction(_direction)




        def _parse_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network = _parse_network(d.pop("network", UNSET))


        def _parse_losing_carrier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        losing_carrier = _parse_losing_carrier(d.pop("losingCarrier", UNSET))


        def _parse_gaining_carrier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gaining_carrier = _parse_gaining_carrier(d.pop("gainingCarrier", UNSET))


        def _parse_order_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_reference = _parse_order_reference(d.pop("orderReference", UNSET))


        def _parse_sales_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_reference = _parse_sales_reference(d.pop("salesReference", UNSET))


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




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_trunk_type(data: object) -> None | Unset | WebhookOrderEventDataTrunkTypeType1 | WebhookOrderEventDataTrunkTypeType2Type1 | WebhookOrderEventDataTrunkTypeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_1 = check_webhook_order_event_data_trunk_type_type_1(data)



                return trunk_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_2_type_1 = check_webhook_order_event_data_trunk_type_type_2_type_1(data)



                return trunk_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_3_type_1 = check_webhook_order_event_data_trunk_type_type_3_type_1(data)



                return trunk_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookOrderEventDataTrunkTypeType1 | WebhookOrderEventDataTrunkTypeType2Type1 | WebhookOrderEventDataTrunkTypeType3Type1, data)

        trunk_type = _parse_trunk_type(d.pop("trunkType", UNSET))


        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        numbers = cast(list[str], d.pop("numbers", UNSET))


        webhook_order_event_data = cls(
            order_id=order_id,
            from_=from_,
            to=to,
            outcome=outcome,
            type_=type_,
            status_reason=status_reason,
            port_reference=port_reference,
            step=step,
            previous_step=previous_step,
            waiting_on=waiting_on,
            scheduled_for=scheduled_for,
            port_out_response_code=port_out_response_code,
            order_type=order_type,
            enterprise_ethernet_step=enterprise_ethernet_step,
            quote_id=quote_id,
            direction=direction,
            network=network,
            losing_carrier=losing_carrier,
            gaining_carrier=gaining_carrier,
            order_reference=order_reference,
            sales_reference=sales_reference,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            trunk=trunk,
            trunk_type=trunk_type,
            service_id=service_id,
            numbers=numbers,
        )


        webhook_order_event_data.additional_properties = d
        return webhook_order_event_data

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
