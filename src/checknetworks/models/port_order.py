from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_order_direction import check_port_order_direction
from ..models.port_order_direction import PortOrderDirection
from ..models.port_order_group import check_port_order_group
from ..models.port_order_group import PortOrderGroup
from ..models.port_order_port_type_type_1 import check_port_order_port_type_type_1
from ..models.port_order_port_type_type_1 import PortOrderPortTypeType1
from ..models.port_order_port_type_type_2_type_1 import check_port_order_port_type_type_2_type_1
from ..models.port_order_port_type_type_2_type_1 import PortOrderPortTypeType2Type1
from ..models.port_order_port_type_type_3_type_1 import check_port_order_port_type_type_3_type_1
from ..models.port_order_port_type_type_3_type_1 import PortOrderPortTypeType3Type1
from ..models.port_order_route_type_type_1 import check_port_order_route_type_type_1
from ..models.port_order_route_type_type_1 import PortOrderRouteTypeType1
from ..models.port_order_route_type_type_2_type_1 import check_port_order_route_type_type_2_type_1
from ..models.port_order_route_type_type_2_type_1 import PortOrderRouteTypeType2Type1
from ..models.port_order_route_type_type_3_type_1 import check_port_order_route_type_type_3_type_1
from ..models.port_order_route_type_type_3_type_1 import PortOrderRouteTypeType3Type1
from ..models.port_state import check_port_state
from ..models.port_state import PortState
from ..models.port_waiting_on_type_1 import check_port_waiting_on_type_1
from ..models.port_waiting_on_type_1 import PortWaitingOnType1
from ..models.port_waiting_on_type_2_type_1 import check_port_waiting_on_type_2_type_1
from ..models.port_waiting_on_type_2_type_1 import PortWaitingOnType2Type1
from ..models.port_waiting_on_type_3_type_1 import check_port_waiting_on_type_3_type_1
from ..models.port_waiting_on_type_3_type_1 import PortWaitingOnType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.port_order_contact_type_0 import PortOrderContactType0
  from ..models.port_order_history_item import PortOrderHistoryItem
  from ..models.port_order_verification_code_type_0 import PortOrderVerificationCodeType0
  from ..models.sms_delivery import SmsDelivery





T = TypeVar("T", bound="PortOrder")



@_attrs_define
class PortOrder:
    """ A number port, in or out, as the portal's port page shows it: its state, who it is waiting on, its history step by
    step, the cutover and why it stopped. Named by `reference`. Times are ISO 8601 with an offset; dates are on your
    account's calendar.

        Attributes:
            reference (str): The port's reference, as `GET /ports/{reference}` takes it. Example: LNP-7K2M9Q.
            direction (PortOrderDirection): `in` brings the numbers onto your account. `out` is a number leaving you for
                another carrier. Our team works that with the gaining carrier.
            numbers (list[str]): The numbers on the port, as E.164 digits. A CAT C range keeps its wildcard tail. `#` is 10
                numbers and `##` is 100. Example: ['61299990001'].
            state (PortState): A number port's real state: the step it is at, not a summary. The same id
                is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
                Each state waits on one party (`waitingOn`):

                | State | Track | `waitingOn` |
                |---|---|---|
                | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams service the port goes
                to; the port is submitted and its code texted once you do. A port you request by API is never a draft |
                | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the number's holder
                confirms the Porting Authority by the emailed link; resend it if they need a new one. Cancelled after 14 days
                without |
                | `requested` | every port-in | `us`: we check the request and send it to the losing carrier |
                | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for approval |
                | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
                | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the number moves on the day |
                | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was sent |
                | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
                | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move |
                | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
                | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining carrier to take the
                number |
                | `activated` | port-in, finished | null: the number is live on our network |
                | `ported_away` | port-out, finished | null: the number has left |
                | `rejected` | finished | null: refused; `statusReason` says why |
                | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

                A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
                `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
                 Example: ppv_sent.
            state_name (str): The state's name, as the portal shows it. Example: PPV Sent.
            group (PortOrderGroup): The portal's tab for the port. `active` is in flight. `completed` is `activated` or
                `ported_away`. `rejected` is `rejected` or `cancelled`.
            waiting_on (None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1): Who the port is
                waiting on now, so you can tell whether to act or wait. `wholesaler` is you, for example with a verification
                code to enter. `us` means we work the next step. `losingCarrier` is the carrier the numbers are leaving, on a
                port-in. `gainingCarrier` is the carrier taking the number, on a port-out. Null once the port has finished. See
                `PortState` for the party each state waits on. Example: wholesaler.
            history (list[PortOrderHistoryItem]): What has happened to the port, oldest first, as the portal's port page
                lists it.
            port_type (None | PortOrderPortTypeType1 | PortOrderPortTypeType2Type1 | PortOrderPortTypeType3Type1 | Unset):
                The kind of port-in. `CatA` is one fixed-line number. `CatC` is a list or range of fixed-line numbers. `Mob` is
                a mobile number. `Inbound` is a 13, 1300 or 1800 number. Null on a port-out.
            next_step (None | str | Unset): The next step in plain words. Null once the port has finished. Example: Enter
                the verification code the number's holder was sent..
            attention (None | str | Unset): Why the port needs a person to look at it, or null. The reasons are a cutover
                date that passed without the number moving, a verification code that lapsed, or a step that has taken longer
                than it should. Example: PPV code expired without validation.
            state_entered_at (datetime.datetime | None | Unset): When the port entered its current state; null once
                finished.
            requested_at (datetime.datetime | None | Unset): When the port was asked for. Null while it is a `draft`.
            preferred_cutover_on (datetime.date | None | Unset): The cutover date you asked for, if any. The carriers set
                the real one.
            cutover_asap (bool | None | Unset): `true` when you asked for the port to cut over as soon as possible. `false`
                on a CAT C port that will choose its date once the losing carrier approves it. Null with no `preferredCutoverOn`
                means no cutover was asked for yet: set one with `PATCH /ports/{reference}`.
            scheduled_for (datetime.datetime | None | Unset): The booked cutover, once the carriers have set it. On a port-
                out, it is the agreed date.
            withdrawal_requested_at (datetime.datetime | None | Unset): Set when you withdrew the port after we sent it to
                the carrier, while we cancel it with them. The port stays `submitted`, `confirmed` or `scheduled` until then.
                Null otherwise.
            test_from (datetime.datetime | None | Unset): When the numbers start routing to your trunk on our network, ahead
                of the cutover, so you can test your PBX. Calls from our network reach you from then, and calls from other
                networks once the numbers move at the cutover. It is 24 hours before the cutover unless you set another time
                with `PATCH /ports/{reference}`. Null until the cutover is booked, and on a mobile port or a port-out.
            test_routing_started_at (datetime.datetime | None | Unset): When the numbers started routing on our network
                ahead of the cutover. Null until then.
            completed_at (datetime.datetime | None | Unset): When the number went live on our network, or left it on a port-
                out.
            authority_on (datetime.date | None | Unset): The day the customer authorised a port-in. Null on a port-out, and
                until the holder confirms a port sent to them. We lodge the port within 60 days of it for a mobile number, or 90
                for any other.
            authority_renew_by (datetime.datetime | None | Unset): Set when the authority expired before the port was
                lodged: we cancel the port at this time unless you send the date of a new one, as `authorityOn` on `PATCH
                /ports/{reference}`. Null otherwise.
            transfer_information_given_at (datetime.datetime | None | Unset): When you confirmed the end customer was given
                the transfer information. The port's page in the portal has it as a PDF. Null on a port-out, and on a port
                requested before we asked for it.
            status_reason (None | str | Unset): Why the port was rejected, withdrawn or cancelled. Null otherwise. Example:
                The account number does not match the losing carrier's records..
            port_out_response_code (None | str | Unset): On a port-out, the industry response code we gave the gaining
                carrier. `000` means approved. Any other code is the reason it was refused. Null on a port-in. Example: 000.
            port_group (None | str | Unset): The reference shared by mobile ports that were lodged together as a list. Each
                port now takes one mobile number, so only older ports have one. Filter on it with `GET /ports?portGroup=`. Null
                on every other port. Example: LNPG-7KQ2XM.
            respond_by (datetime.datetime | None | Unset): On a port-out to another Check Networks client, until when you
                may object to it with `POST /ports/{reference}/object`. Without an objection the number moves at `scheduledFor`.
                Null on every other port, and once the time has passed. You are never told who the other client is, and they are
                never told who you are. Example: 2027-02-16T10:00:00+10:00.
            losing_provider (None | str | Unset): The provider the numbers are leaving, on a port-in. Example: Telstra.
            carrier_reference (None | str | Unset): The losing carrier's reference for the port, once it has one.
            end_user_name (None | str | Unset): The legal holder of the numbers, as given on the request.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user the port is for, by its number: the one the port named in `endUser`,
                else the end user of the trunk the numbers land on. Null for your own. Example: 100042.
            trunk (None | str | Unset): The `sipUsername` of the trunk the numbers land on. Null when they land on none.
            route_type (None | PortOrderRouteTypeType1 | PortOrderRouteTypeType2Type1 | PortOrderRouteTypeType3Type1 |
                Unset): Where calls go once a port-in completes. `hosted_pbx` is chosen in the portal only. `disconnected` rings
                nowhere until you route the number. Null on a port-out.
            route_target (None | str | Unset): The trunk's `sipUsername`, a Teams Direct Routing service's `label`, the
                forward number, the SIP URI or the hosted PBX's name. Null when `disconnected`.
            sms_delivery (None | SmsDelivery | Unset): Where a mobile port's inbound SMS go once it completes, as chosen on
                the port. From then on, `GET /numbers/{number}` has the number's own. Null on any other port.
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
            emergency_address_id (None | Unset | UUID): The emergency address the numbers are listed at once live.
            contact (None | PortOrderContactType0 | Unset): Who we email about a port-in. Null on a port-out.
            verification_code (None | PortOrderVerificationCodeType0 | Unset): A mobile port's verification code. Null on
                every other port. A code lasts 30 minutes. Send a fresh one with `POST /ports/{reference}/verification-code`.
                Five wrong codes per port reject the port. We count them across every code sent.
     """

    reference: str
    direction: PortOrderDirection
    numbers: list[str]
    state: PortState
    state_name: str
    group: PortOrderGroup
    waiting_on: None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1
    history: list[PortOrderHistoryItem]
    port_type: None | PortOrderPortTypeType1 | PortOrderPortTypeType2Type1 | PortOrderPortTypeType3Type1 | Unset = UNSET
    next_step: None | str | Unset = UNSET
    attention: None | str | Unset = UNSET
    state_entered_at: datetime.datetime | None | Unset = UNSET
    requested_at: datetime.datetime | None | Unset = UNSET
    preferred_cutover_on: datetime.date | None | Unset = UNSET
    cutover_asap: bool | None | Unset = UNSET
    scheduled_for: datetime.datetime | None | Unset = UNSET
    withdrawal_requested_at: datetime.datetime | None | Unset = UNSET
    test_from: datetime.datetime | None | Unset = UNSET
    test_routing_started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    authority_on: datetime.date | None | Unset = UNSET
    authority_renew_by: datetime.datetime | None | Unset = UNSET
    transfer_information_given_at: datetime.datetime | None | Unset = UNSET
    status_reason: None | str | Unset = UNSET
    port_out_response_code: None | str | Unset = UNSET
    port_group: None | str | Unset = UNSET
    respond_by: datetime.datetime | None | Unset = UNSET
    losing_provider: None | str | Unset = UNSET
    carrier_reference: None | str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    route_type: None | PortOrderRouteTypeType1 | PortOrderRouteTypeType2Type1 | PortOrderRouteTypeType3Type1 | Unset = UNSET
    route_target: None | str | Unset = UNSET
    sms_delivery: None | SmsDelivery | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    emergency_address_id: None | Unset | UUID = UNSET
    contact: None | PortOrderContactType0 | Unset = UNSET
    verification_code: None | PortOrderVerificationCodeType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_order_contact_type_0 import PortOrderContactType0 # noqa: PLC0415
        from ..models.port_order_history_item import PortOrderHistoryItem # noqa: PLC0415
        from ..models.port_order_verification_code_type_0 import PortOrderVerificationCodeType0 # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        reference = self.reference

        direction: str = self.direction

        numbers = self.numbers



        state: str = self.state

        state_name = self.state_name

        group: str = self.group

        waiting_on: None | str
        if isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        elif isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        elif isinstance(self.waiting_on, str):
            waiting_on = self.waiting_on
        else:
            waiting_on = self.waiting_on

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)



        port_type: None | str | Unset
        if isinstance(self.port_type, Unset):
            port_type = UNSET
        elif isinstance(self.port_type, str):
            port_type = self.port_type
        elif isinstance(self.port_type, str):
            port_type = self.port_type
        elif isinstance(self.port_type, str):
            port_type = self.port_type
        else:
            port_type = self.port_type

        next_step: None | str | Unset
        if isinstance(self.next_step, Unset):
            next_step = UNSET
        else:
            next_step = self.next_step

        attention: None | str | Unset
        if isinstance(self.attention, Unset):
            attention = UNSET
        else:
            attention = self.attention

        state_entered_at: None | str | Unset
        if isinstance(self.state_entered_at, Unset):
            state_entered_at = UNSET
        elif isinstance(self.state_entered_at, datetime.datetime):
            state_entered_at = self.state_entered_at.isoformat()
        else:
            state_entered_at = self.state_entered_at

        requested_at: None | str | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        elif isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        preferred_cutover_on: None | str | Unset
        if isinstance(self.preferred_cutover_on, Unset):
            preferred_cutover_on = UNSET
        elif isinstance(self.preferred_cutover_on, datetime.date):
            preferred_cutover_on = self.preferred_cutover_on.isoformat()
        else:
            preferred_cutover_on = self.preferred_cutover_on

        cutover_asap: bool | None | Unset
        if isinstance(self.cutover_asap, Unset):
            cutover_asap = UNSET
        else:
            cutover_asap = self.cutover_asap

        scheduled_for: None | str | Unset
        if isinstance(self.scheduled_for, Unset):
            scheduled_for = UNSET
        elif isinstance(self.scheduled_for, datetime.datetime):
            scheduled_for = self.scheduled_for.isoformat()
        else:
            scheduled_for = self.scheduled_for

        withdrawal_requested_at: None | str | Unset
        if isinstance(self.withdrawal_requested_at, Unset):
            withdrawal_requested_at = UNSET
        elif isinstance(self.withdrawal_requested_at, datetime.datetime):
            withdrawal_requested_at = self.withdrawal_requested_at.isoformat()
        else:
            withdrawal_requested_at = self.withdrawal_requested_at

        test_from: None | str | Unset
        if isinstance(self.test_from, Unset):
            test_from = UNSET
        elif isinstance(self.test_from, datetime.datetime):
            test_from = self.test_from.isoformat()
        else:
            test_from = self.test_from

        test_routing_started_at: None | str | Unset
        if isinstance(self.test_routing_started_at, Unset):
            test_routing_started_at = UNSET
        elif isinstance(self.test_routing_started_at, datetime.datetime):
            test_routing_started_at = self.test_routing_started_at.isoformat()
        else:
            test_routing_started_at = self.test_routing_started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        authority_on: None | str | Unset
        if isinstance(self.authority_on, Unset):
            authority_on = UNSET
        elif isinstance(self.authority_on, datetime.date):
            authority_on = self.authority_on.isoformat()
        else:
            authority_on = self.authority_on

        authority_renew_by: None | str | Unset
        if isinstance(self.authority_renew_by, Unset):
            authority_renew_by = UNSET
        elif isinstance(self.authority_renew_by, datetime.datetime):
            authority_renew_by = self.authority_renew_by.isoformat()
        else:
            authority_renew_by = self.authority_renew_by

        transfer_information_given_at: None | str | Unset
        if isinstance(self.transfer_information_given_at, Unset):
            transfer_information_given_at = UNSET
        elif isinstance(self.transfer_information_given_at, datetime.datetime):
            transfer_information_given_at = self.transfer_information_given_at.isoformat()
        else:
            transfer_information_given_at = self.transfer_information_given_at

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        port_out_response_code: None | str | Unset
        if isinstance(self.port_out_response_code, Unset):
            port_out_response_code = UNSET
        else:
            port_out_response_code = self.port_out_response_code

        port_group: None | str | Unset
        if isinstance(self.port_group, Unset):
            port_group = UNSET
        else:
            port_group = self.port_group

        respond_by: None | str | Unset
        if isinstance(self.respond_by, Unset):
            respond_by = UNSET
        elif isinstance(self.respond_by, datetime.datetime):
            respond_by = self.respond_by.isoformat()
        else:
            respond_by = self.respond_by

        losing_provider: None | str | Unset
        if isinstance(self.losing_provider, Unset):
            losing_provider = UNSET
        else:
            losing_provider = self.losing_provider

        carrier_reference: None | str | Unset
        if isinstance(self.carrier_reference, Unset):
            carrier_reference = UNSET
        else:
            carrier_reference = self.carrier_reference

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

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

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

        route_type: None | str | Unset
        if isinstance(self.route_type, Unset):
            route_type = UNSET
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        else:
            route_type = self.route_type

        route_target: None | str | Unset
        if isinstance(self.route_target, Unset):
            route_target = UNSET
        else:
            route_target = self.route_target

        sms_delivery: dict[str, Any] | None | Unset
        if isinstance(self.sms_delivery, Unset):
            sms_delivery = UNSET
        elif isinstance(self.sms_delivery, SmsDelivery):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        emergency_address_id: None | str | Unset
        if isinstance(self.emergency_address_id, Unset):
            emergency_address_id = UNSET
        elif isinstance(self.emergency_address_id, UUID):
            emergency_address_id = str(self.emergency_address_id)
        else:
            emergency_address_id = self.emergency_address_id

        contact: dict[str, Any] | None | Unset
        if isinstance(self.contact, Unset):
            contact = UNSET
        elif isinstance(self.contact, PortOrderContactType0):
            contact = self.contact.to_dict()
        else:
            contact = self.contact

        verification_code: dict[str, Any] | None | Unset
        if isinstance(self.verification_code, Unset):
            verification_code = UNSET
        elif isinstance(self.verification_code, PortOrderVerificationCodeType0):
            verification_code = self.verification_code.to_dict()
        else:
            verification_code = self.verification_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "direction": direction,
            "numbers": numbers,
            "state": state,
            "stateName": state_name,
            "group": group,
            "waitingOn": waiting_on,
            "history": history,
        })
        if port_type is not UNSET:
            field_dict["portType"] = port_type
        if next_step is not UNSET:
            field_dict["nextStep"] = next_step
        if attention is not UNSET:
            field_dict["attention"] = attention
        if state_entered_at is not UNSET:
            field_dict["stateEnteredAt"] = state_entered_at
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if preferred_cutover_on is not UNSET:
            field_dict["preferredCutoverOn"] = preferred_cutover_on
        if cutover_asap is not UNSET:
            field_dict["cutoverAsap"] = cutover_asap
        if scheduled_for is not UNSET:
            field_dict["scheduledFor"] = scheduled_for
        if withdrawal_requested_at is not UNSET:
            field_dict["withdrawalRequestedAt"] = withdrawal_requested_at
        if test_from is not UNSET:
            field_dict["testFrom"] = test_from
        if test_routing_started_at is not UNSET:
            field_dict["testRoutingStartedAt"] = test_routing_started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if authority_on is not UNSET:
            field_dict["authorityOn"] = authority_on
        if authority_renew_by is not UNSET:
            field_dict["authorityRenewBy"] = authority_renew_by
        if transfer_information_given_at is not UNSET:
            field_dict["transferInformationGivenAt"] = transfer_information_given_at
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if port_out_response_code is not UNSET:
            field_dict["portOutResponseCode"] = port_out_response_code
        if port_group is not UNSET:
            field_dict["portGroup"] = port_group
        if respond_by is not UNSET:
            field_dict["respondBy"] = respond_by
        if losing_provider is not UNSET:
            field_dict["losingProvider"] = losing_provider
        if carrier_reference is not UNSET:
            field_dict["carrierReference"] = carrier_reference
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if route_type is not UNSET:
            field_dict["routeType"] = route_type
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if sms_delivery is not UNSET:
            field_dict["smsDelivery"] = sms_delivery
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if contact is not UNSET:
            field_dict["contact"] = contact
        if verification_code is not UNSET:
            field_dict["verificationCode"] = verification_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_order_contact_type_0 import PortOrderContactType0 # noqa: PLC0415
        from ..models.port_order_history_item import PortOrderHistoryItem # noqa: PLC0415
        from ..models.port_order_verification_code_type_0 import PortOrderVerificationCodeType0 # noqa: PLC0415
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference")

        direction = check_port_order_direction(d.pop("direction"))




        numbers = cast(list[str], d.pop("numbers"))


        state = check_port_state(d.pop("state"))




        state_name = d.pop("stateName")

        group = check_port_order_group(d.pop("group"))




        def _parse_waiting_on(data: object) -> None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1:
            if data is None:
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
            return cast(None | PortWaitingOnType1 | PortWaitingOnType2Type1 | PortWaitingOnType3Type1, data)

        waiting_on = _parse_waiting_on(d.pop("waitingOn"))


        history = []
        _history = d.pop("history")
        for history_item_data in (_history):
            history_item = PortOrderHistoryItem.from_dict(history_item_data)



            history.append(history_item)


        def _parse_port_type(data: object) -> None | PortOrderPortTypeType1 | PortOrderPortTypeType2Type1 | PortOrderPortTypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_type_type_1 = check_port_order_port_type_type_1(data)



                return port_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_type_type_2_type_1 = check_port_order_port_type_type_2_type_1(data)



                return port_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_type_type_3_type_1 = check_port_order_port_type_type_3_type_1(data)



                return port_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortOrderPortTypeType1 | PortOrderPortTypeType2Type1 | PortOrderPortTypeType3Type1 | Unset, data)

        port_type = _parse_port_type(d.pop("portType", UNSET))


        def _parse_next_step(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_step = _parse_next_step(d.pop("nextStep", UNSET))


        def _parse_attention(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attention = _parse_attention(d.pop("attention", UNSET))


        def _parse_state_entered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_entered_at_type_0 = datetime.datetime.fromisoformat(data)



                return state_entered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        state_entered_at = _parse_state_entered_at(d.pop("stateEnteredAt", UNSET))


        def _parse_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requestedAt", UNSET))


        def _parse_preferred_cutover_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_cutover_on_type_0 = datetime.date.fromisoformat(data)



                return preferred_cutover_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        preferred_cutover_on = _parse_preferred_cutover_on(d.pop("preferredCutoverOn", UNSET))


        def _parse_cutover_asap(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cutover_asap = _parse_cutover_asap(d.pop("cutoverAsap", UNSET))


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


        def _parse_withdrawal_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawal_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return withdrawal_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        withdrawal_requested_at = _parse_withdrawal_requested_at(d.pop("withdrawalRequestedAt", UNSET))


        def _parse_test_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                test_from_type_0 = datetime.datetime.fromisoformat(data)



                return test_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        test_from = _parse_test_from(d.pop("testFrom", UNSET))


        def _parse_test_routing_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                test_routing_started_at_type_0 = datetime.datetime.fromisoformat(data)



                return test_routing_started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        test_routing_started_at = _parse_test_routing_started_at(d.pop("testRoutingStartedAt", UNSET))


        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        def _parse_authority_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_on_type_0 = datetime.date.fromisoformat(data)



                return authority_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        authority_on = _parse_authority_on(d.pop("authorityOn", UNSET))


        def _parse_authority_renew_by(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_renew_by_type_0 = datetime.datetime.fromisoformat(data)



                return authority_renew_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        authority_renew_by = _parse_authority_renew_by(d.pop("authorityRenewBy", UNSET))


        def _parse_transfer_information_given_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transfer_information_given_at_type_0 = datetime.datetime.fromisoformat(data)



                return transfer_information_given_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        transfer_information_given_at = _parse_transfer_information_given_at(d.pop("transferInformationGivenAt", UNSET))


        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_reason = _parse_status_reason(d.pop("statusReason", UNSET))


        def _parse_port_out_response_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port_out_response_code = _parse_port_out_response_code(d.pop("portOutResponseCode", UNSET))


        def _parse_port_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port_group = _parse_port_group(d.pop("portGroup", UNSET))


        def _parse_respond_by(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                respond_by_type_0 = datetime.datetime.fromisoformat(data)



                return respond_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        respond_by = _parse_respond_by(d.pop("respondBy", UNSET))


        def _parse_losing_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        losing_provider = _parse_losing_provider(d.pop("losingProvider", UNSET))


        def _parse_carrier_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_reference = _parse_carrier_reference(d.pop("carrierReference", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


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


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_route_type(data: object) -> None | PortOrderRouteTypeType1 | PortOrderRouteTypeType2Type1 | PortOrderRouteTypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_1 = check_port_order_route_type_type_1(data)



                return route_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_2_type_1 = check_port_order_route_type_type_2_type_1(data)



                return route_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_3_type_1 = check_port_order_route_type_type_3_type_1(data)



                return route_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortOrderRouteTypeType1 | PortOrderRouteTypeType2Type1 | PortOrderRouteTypeType3Type1 | Unset, data)

        route_type = _parse_route_type(d.pop("routeType", UNSET))


        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        def _parse_sms_delivery(data: object) -> None | SmsDelivery | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sms_delivery_type_0 = SmsDelivery.from_dict(data)



                return sms_delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDelivery | Unset, data)

        sms_delivery = _parse_sms_delivery(d.pop("smsDelivery", UNSET))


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




        def _parse_emergency_address_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emergency_address_id_type_0 = UUID(data)



                return emergency_address_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        emergency_address_id = _parse_emergency_address_id(d.pop("emergencyAddressId", UNSET))


        def _parse_contact(data: object) -> None | PortOrderContactType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contact_type_0 = PortOrderContactType0.from_dict(data)



                return contact_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortOrderContactType0 | Unset, data)

        contact = _parse_contact(d.pop("contact", UNSET))


        def _parse_verification_code(data: object) -> None | PortOrderVerificationCodeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verification_code_type_0 = PortOrderVerificationCodeType0.from_dict(data)



                return verification_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortOrderVerificationCodeType0 | Unset, data)

        verification_code = _parse_verification_code(d.pop("verificationCode", UNSET))


        port_order = cls(
            reference=reference,
            direction=direction,
            numbers=numbers,
            state=state,
            state_name=state_name,
            group=group,
            waiting_on=waiting_on,
            history=history,
            port_type=port_type,
            next_step=next_step,
            attention=attention,
            state_entered_at=state_entered_at,
            requested_at=requested_at,
            preferred_cutover_on=preferred_cutover_on,
            cutover_asap=cutover_asap,
            scheduled_for=scheduled_for,
            withdrawal_requested_at=withdrawal_requested_at,
            test_from=test_from,
            test_routing_started_at=test_routing_started_at,
            completed_at=completed_at,
            authority_on=authority_on,
            authority_renew_by=authority_renew_by,
            transfer_information_given_at=transfer_information_given_at,
            status_reason=status_reason,
            port_out_response_code=port_out_response_code,
            port_group=port_group,
            respond_by=respond_by,
            losing_provider=losing_provider,
            carrier_reference=carrier_reference,
            end_user_name=end_user_name,
            brand=brand,
            end_user=end_user,
            trunk=trunk,
            route_type=route_type,
            route_target=route_target,
            sms_delivery=sms_delivery,
            external_ref=external_ref,
            metadata=metadata,
            emergency_address_id=emergency_address_id,
            contact=contact,
            verification_code=verification_code,
        )


        port_order.additional_properties = d
        return port_order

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
