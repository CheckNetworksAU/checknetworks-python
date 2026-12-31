from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.calling_permission import CallingPermission
from ..models.calling_permission import check_calling_permission
from ..models.recording_retention import check_recording_retention
from ..models.recording_retention import RecordingRetention
from ..models.sip_trunk_auth_method import check_sip_trunk_auth_method
from ..models.sip_trunk_auth_method import SipTrunkAuthMethod
from ..models.sip_trunk_country import check_sip_trunk_country
from ..models.sip_trunk_country import SipTrunkCountry
from ..models.sip_trunk_currency import check_sip_trunk_currency
from ..models.sip_trunk_currency import SipTrunkCurrency
from ..models.sip_trunk_default_state_type_1 import check_sip_trunk_default_state_type_1
from ..models.sip_trunk_default_state_type_1 import SipTrunkDefaultStateType1
from ..models.sip_trunk_default_state_type_2_type_1 import check_sip_trunk_default_state_type_2_type_1
from ..models.sip_trunk_default_state_type_2_type_1 import SipTrunkDefaultStateType2Type1
from ..models.sip_trunk_default_state_type_3_type_1 import check_sip_trunk_default_state_type_3_type_1
from ..models.sip_trunk_default_state_type_3_type_1 import SipTrunkDefaultStateType3Type1
from ..models.sip_trunk_media_location_from import check_sip_trunk_media_location_from
from ..models.sip_trunk_media_location_from import SipTrunkMediaLocationFrom
from ..models.sip_trunk_provisioning_state import check_sip_trunk_provisioning_state
from ..models.sip_trunk_provisioning_state import SipTrunkProvisioningState
from ..models.sip_trunk_status import check_sip_trunk_status
from ..models.sip_trunk_status import SipTrunkStatus
from ..models.sip_trunk_suspended_by_type_1 import check_sip_trunk_suspended_by_type_1
from ..models.sip_trunk_suspended_by_type_1 import SipTrunkSuspendedByType1
from ..models.sip_trunk_suspended_by_type_2_type_1 import check_sip_trunk_suspended_by_type_2_type_1
from ..models.sip_trunk_suspended_by_type_2_type_1 import SipTrunkSuspendedByType2Type1
from ..models.sip_trunk_suspended_by_type_3_type_1 import check_sip_trunk_suspended_by_type_3_type_1
from ..models.sip_trunk_suspended_by_type_3_type_1 import SipTrunkSuspendedByType3Type1
from ..models.sip_trunk_type import check_sip_trunk_type
from ..models.sip_trunk_type import SipTrunkType
from ..models.trunk_number_format import check_trunk_number_format
from ..models.trunk_number_format import TrunkNumberFormat
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.booked_change_ref_type_0 import BookedChangeRefType0
  from ..models.connection_details import ConnectionDetails
  from ..models.metadata import Metadata
  from ..models.sip_trunk_international_hold_type_0 import SipTrunkInternationalHoldType0
  from ..models.sip_trunk_pending_plan_change_type_0 import SipTrunkPendingPlanChangeType0
  from ..models.trunk_ip_entry import TrunkIpEntry





T = TypeVar("T", bound="CreateTrunkResponse201ResultType0")



@_attrs_define
class CreateTrunkResponse201ResultType0:
    """ 
        Attributes:
            id (UUID | Unset): The trunk's public id. Every trunk has one, including a trunk set up without a SIP
                credential, so every `/trunks/{username}` endpoint accepts it in place of the SIP username. Trunk events carry
                it as `trunkId`. The internal database id is never exposed. Example: 9b2f6c1e-4a7d-4f0e-8d3a-2c5b7e9f1a04.
            name (str | Unset): A friendly name for this trunk.
            description (None | str | Unset): An optional description for this trunk, for your own use. Only the API sets
                and returns it. The portal does not show it.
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
            auth_method (SipTrunkAuthMethod | Unset): The SIP authentication method. A trunk is always `both`. It accepts
                either registration with its credential or a source IP on its IP ACL. The other values remain for compatibility.
                We never return them for a trunk.
            sip_username (None | str | Unset): The trunk's platform-generated SIP digest username. Every
                `/trunks/{username}` endpoint accepts it, as it accepts `id`. Null on a trunk set up without a SIP credential.
                That trunk authenticates only by IP, so address it by its `id`. Example: 784512.
            sip_domain (str | Unset): The SIP domain for this trunk. Example: sip.checknetworks.com.au.
            type_ (SipTrunkType | Unset): The trunk's plan. It decides the price. On `ultimate` each channel is a recurring
                billed assignment. On `payg` the channels are a ceiling and outbound calls are metered per use.
            product_sku (str | Unset): The product the trunk's plan bills: the channel product on `ultimate`, the calls
                product on `payg`. Your price for it is the row with this `productSku` on `GET /account/pricing`. Example:
                BUND_ULTIMATE_SIP_CHANNEL.
            channels (int | None | Unset): Maximum concurrent calls allowed on this trunk. On `ultimate` this is also the
                number of channels billed. On `payg` it is a ceiling only. **Null means no trunk-level ceiling.** Your account-
                wide limit still applies. `0` is different: it allows no calls at all, in or out, until you raise it. 000 always
                connects.
            max_inbound (int | None | Unset): Maximum concurrent inbound calls, within `channels`. Null means inbound calls
                have no limit of their own and share `channels`. `0` delivers no inbound calls to the trunk. If `channels` falls
                below it, it falls to match.
            max_outbound (int | None | Unset): Maximum concurrent outbound calls, within `channels`. Null means outbound
                calls have no limit of their own and share `channels`. `0` allows no outbound calls. 000 always connects. If
                `channels` falls below it, it falls to match.
            max_international (int | None | Unset): Maximum concurrent international calls. **Null means no trunk-level
                limit.** The trunk inherits your account's cap. It is not capped at zero. Setting it to `0` is different, and
                blocks international calling on this trunk. A limit applies only while `International` is among
                `callingPermissions`. Without it this is null.
            cps_limit (int | Unset): Maximum calls per second.
            fax_enabled (bool | Unset): Always `true`: every trunk passes T.38 fax. It cannot be changed, and `POST /trunks`
                refuses it with a 422. It is kept so existing clients still read it.
            active_calls (int | Unset): Calls up on the trunk now, as the portal's Concurrency card counts them. `GET
                /voice/calls/active?trunk=` lists them.
            recording_enabled (bool | Unset): Whether call recording is on. When it is, every call on the trunk is recorded.
            recording_retention (RecordingRetention | Unset): How long the service's call recordings are kept before they
                are deleted. `standard` keeps them for 90 days, at no charge. `1y`, `2y` and `7y` keep them for 1, 2 or 7 years,
                each a monthly add-on at your price book's price. A longer period is offered once your price book prices it.
                Cancelling the service ends the add-on and puts the period back to `standard`. Example: standard.
            calling_permissions (list[CallingPermission] | Unset): The calling-permission classes applied to this trunk,
                which is its call barring. `AUEmergency` and `AUFreecall` are always listed. We never bar 000 or freecall
                numbers.
            default_caller_id (None | str | Unset): The default outbound caller ID presented for calls from this trunk.
            force_private_cli (bool | Unset): Whether all outbound calls present as Private/Anonymous regardless of the
                caller ID set.
            force_outbound_cli (bool | Unset): Whether every outbound call presents `defaultCallerId`, whatever caller ID
                the PBX sends.
            default_state (None | SipTrunkDefaultStateType1 | SipTrunkDefaultStateType2Type1 |
                SipTrunkDefaultStateType3Type1 | Unset): The default registration state for this trunk. Null when none is set.
            country (SipTrunkCountry | Unset): The trunk's country, as an ISO 3166 code. It decides how a number dialled on
                the trunk is read, which call permission a call needs and which numbers are emergency calls: 000, 112 and 106 on
                an `AU` trunk, 111 on an `NZ` trunk. Set when the trunk is created. Example: AU.
            media_location_from (SipTrunkMediaLocationFrom | Unset): Where a call's location is taken from to choose the
                media server that carries its audio. `trunk` uses the trunk's default state first, then the caller's address;
                `caller` uses the caller's address first, then the default state. It has no effect until Check Networks carries
                customer call audio on media nodes; until then audio is carried as before. Default: 'trunk'. Example: trunk.
            status (SipTrunkStatus | Unset): A `suspended` trunk makes and receives no calls. We refuse new outbound calls.
                We refuse calls to its numbers before they reach your PBX. It still places 000 (and 112 and 106) calls. For an
                hour after one, we deliver calls to its numbers so the emergency service can call back. See `suspendedBy`.
            suspended_by (None | SipTrunkSuspendedByType1 | SipTrunkSuspendedByType2Type1 | SipTrunkSuspendedByType3Type1 |
                Unset): Who suspended the trunk, while `status` is `suspended`. `account` means you did, in the portal or with
                `POST /trunks/{username}/suspend`. You can resume it. `checkNetworks` means we placed a hold, for example for
                non-payment or fraud. Only we lift it, and `POST /trunks/{username}/resume` answers 409. Null when the trunk is
                not suspended.
            called_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
            caller_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
            provisioning_state (SipTrunkProvisioningState | Unset): Whether the trunk's latest change (to the trunk, its SIP
                credential or its IP ACL) has reached every customer SBC. It is `pending` until the next network reload, which
                runs every minute. It is `active` once every SBC has the change. A new trunk reads `pending` at first. Wait for
                `active` before a test call.
            provisioned_at (datetime.datetime | None | Unset): When the voice network was first confirmed to hold the
                trunk's latest change. Null while `provisioningState` is `pending`.
            international_hold (None | SipTrunkInternationalHoldType0 | Unset): An international-cap hold on the trunk, or
                null. While it is in force we refuse the trunk's international calls. Calls within Australia, and 000, still go.
                Raise a support ticket to have it released.
            pending_plan_change (None | SipTrunkPendingPlanChangeType0 | Unset): A plan or channel change booked for the
                next billing cycle, or null. A downgrade made with `PATCH /trunks/{username}` is booked this way. `DELETE
                /trunks/{username}/plan-change` cancels it.
            booked_change (BookedChangeRefType0 | None | Unset): The change booked on this service or trunk for a later
                date, or null when there is none. `GET /account/booked-changes` lists it in full. `DELETE /account/booked-
                changes/{id}` cancels it.
            connection (ConnectionDetails | Unset): What a PBX, ATA or phone needs to connect to a trunk or Residential
                Line, as the portal's Trunk Configuration panel shows it.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user this trunk belongs to, by its public number. Its calls are billed to
                that end user. Null when the trunk is your own. Example: 100042.
            allowed_countries (list[str] | None | Unset): This trunk's own list of countries it may call (ISO 3166 alpha-2),
                or null when it follows your account's list. Example: ['GB'].
            effective_allowed_countries (list[str] | Unset): The countries this trunk's international calls may reach. It is
                the trunk's own list, else your account's. We refuse a call to any other country. Calls to Australia and New
                Zealand follow `callingPermissions`. New Zealand is `NZMobile` and `NZNational`, and is never in a list. High-
                risk destinations stay blocked whatever the list says. 000 always connects. Example: ['GB', 'US'].
            follows_account_list (bool | Unset): True when the trunk has no list of its own and follows your account's.
            daily_spend_cap_ex_gst (None | str | Unset): The trunk's daily spend cap, ex GST, as a dollar string. Null is no
                cap. We measure the cap on our rated cost to you for the trunk's outbound calls since midnight Brisbane time.
                Example: 50.00.
            daily_spend_cap_gst (None | str | Unset): The GST on the cap. Example: 5.00.
            daily_spend_cap_inc_gst (None | str | Unset): The cap with GST. Example: 55.00.
            spend_today_ex_gst (str | Unset): The trunk's outbound calls today, ex GST, since midnight Brisbane time. A call
                counts when it ends, so calls still up are not in it yet. Example: 12.40.
            spend_today_gst (str | Unset):  Example: 1.24.
            spend_today_inc_gst (str | Unset):  Example: 13.64.
            spend_cap_held (bool | Unset): True while the trunk is held for reaching its daily spend cap. We refuse its
                outbound calls, all but 000 and 1800. Inbound calls are not affected.
            spend_cap_releases_at (datetime.datetime | None | Unset): When the hold lifts by itself, the next midnight
                Brisbane time. Null when the trunk is not held. Release Spend Cap Hold lifts it sooner.
            international_daily_spend_cap_ex_gst (None | str | Unset): The trunk's daily spend cap on international calls
                alone, ex GST, as a dollar string. Null is no separate cap. It is measured as `dailySpendCapExGst` is, on
                international calls only, and both caps apply. Calls to New Zealand are not counted. Null without
                `International` among `callingPermissions`. Example: 20.00.
            international_daily_spend_cap_gst (None | str | Unset): The GST on the international cap. Example: 2.00.
            international_daily_spend_cap_inc_gst (None | str | Unset): The international cap with GST. Example: 22.00.
            international_spend_today_ex_gst (str | Unset): The trunk's international calls today, ex GST, since midnight
                Brisbane time. It is part of `spendTodayExGst`. A call counts when it ends. Example: 4.10.
            international_spend_today_gst (str | Unset):  Example: 0.41.
            international_spend_today_inc_gst (str | Unset):  Example: 4.51.
            international_spend_cap_held (bool | Unset): True while the trunk is held for reaching its international daily
                spend cap. We refuse its international calls and nothing else.
            international_spend_cap_releases_at (datetime.datetime | None | Unset): When the international hold lifts by
                itself, the next midnight Brisbane time. Null when there is none. Release Spend Cap Hold lifts it sooner.
            currency (SipTrunkCurrency | Unset):
            ips (list[TrunkIpEntry] | Unset): IP ACL entries for this trunk. Empty when the trunk authenticates only by
                registration.
            created_at (datetime.datetime | None | Unset): When the trunk was created, in UTC.
            updated_at (datetime.datetime | None | Unset): When the trunk last changed, in UTC.
            sip_password (str | Unset): The generated SIP password. To read it again later, call `GET
                /trunks/{username}/credential`, which needs `secrets:read`.
     """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    auth_method: SipTrunkAuthMethod | Unset = UNSET
    sip_username: None | str | Unset = UNSET
    sip_domain: str | Unset = UNSET
    type_: SipTrunkType | Unset = UNSET
    product_sku: str | Unset = UNSET
    channels: int | None | Unset = UNSET
    max_inbound: int | None | Unset = UNSET
    max_outbound: int | None | Unset = UNSET
    max_international: int | None | Unset = UNSET
    cps_limit: int | Unset = UNSET
    fax_enabled: bool | Unset = UNSET
    active_calls: int | Unset = UNSET
    recording_enabled: bool | Unset = UNSET
    recording_retention: RecordingRetention | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    default_caller_id: None | str | Unset = UNSET
    force_private_cli: bool | Unset = UNSET
    force_outbound_cli: bool | Unset = UNSET
    default_state: None | SipTrunkDefaultStateType1 | SipTrunkDefaultStateType2Type1 | SipTrunkDefaultStateType3Type1 | Unset = UNSET
    country: SipTrunkCountry | Unset = UNSET
    media_location_from: SipTrunkMediaLocationFrom | Unset = 'trunk'
    status: SipTrunkStatus | Unset = UNSET
    suspended_by: None | SipTrunkSuspendedByType1 | SipTrunkSuspendedByType2Type1 | SipTrunkSuspendedByType3Type1 | Unset = UNSET
    called_number_format: TrunkNumberFormat | Unset = UNSET
    caller_number_format: TrunkNumberFormat | Unset = UNSET
    provisioning_state: SipTrunkProvisioningState | Unset = UNSET
    provisioned_at: datetime.datetime | None | Unset = UNSET
    international_hold: None | SipTrunkInternationalHoldType0 | Unset = UNSET
    pending_plan_change: None | SipTrunkPendingPlanChangeType0 | Unset = UNSET
    booked_change: BookedChangeRefType0 | None | Unset = UNSET
    connection: ConnectionDetails | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    effective_allowed_countries: list[str] | Unset = UNSET
    follows_account_list: bool | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    daily_spend_cap_gst: None | str | Unset = UNSET
    daily_spend_cap_inc_gst: None | str | Unset = UNSET
    spend_today_ex_gst: str | Unset = UNSET
    spend_today_gst: str | Unset = UNSET
    spend_today_inc_gst: str | Unset = UNSET
    spend_cap_held: bool | Unset = UNSET
    spend_cap_releases_at: datetime.datetime | None | Unset = UNSET
    international_daily_spend_cap_ex_gst: None | str | Unset = UNSET
    international_daily_spend_cap_gst: None | str | Unset = UNSET
    international_daily_spend_cap_inc_gst: None | str | Unset = UNSET
    international_spend_today_ex_gst: str | Unset = UNSET
    international_spend_today_gst: str | Unset = UNSET
    international_spend_today_inc_gst: str | Unset = UNSET
    international_spend_cap_held: bool | Unset = UNSET
    international_spend_cap_releases_at: datetime.datetime | None | Unset = UNSET
    currency: SipTrunkCurrency | Unset = UNSET
    ips: list[TrunkIpEntry] | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    sip_password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        from ..models.connection_details import ConnectionDetails # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sip_trunk_international_hold_type_0 import SipTrunkInternationalHoldType0 # noqa: PLC0415
        from ..models.sip_trunk_pending_plan_change_type_0 import SipTrunkPendingPlanChangeType0 # noqa: PLC0415
        from ..models.trunk_ip_entry import TrunkIpEntry # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        auth_method: str | Unset = UNSET
        if not isinstance(self.auth_method, Unset):
            auth_method = self.auth_method


        sip_username: None | str | Unset
        if isinstance(self.sip_username, Unset):
            sip_username = UNSET
        else:
            sip_username = self.sip_username

        sip_domain = self.sip_domain

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        product_sku = self.product_sku

        channels: int | None | Unset
        if isinstance(self.channels, Unset):
            channels = UNSET
        else:
            channels = self.channels

        max_inbound: int | None | Unset
        if isinstance(self.max_inbound, Unset):
            max_inbound = UNSET
        else:
            max_inbound = self.max_inbound

        max_outbound: int | None | Unset
        if isinstance(self.max_outbound, Unset):
            max_outbound = UNSET
        else:
            max_outbound = self.max_outbound

        max_international: int | None | Unset
        if isinstance(self.max_international, Unset):
            max_international = UNSET
        else:
            max_international = self.max_international

        cps_limit = self.cps_limit

        fax_enabled = self.fax_enabled

        active_calls = self.active_calls

        recording_enabled = self.recording_enabled

        recording_retention: str | Unset = UNSET
        if not isinstance(self.recording_retention, Unset):
            recording_retention = self.recording_retention


        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = []
            for calling_permissions_item_data in self.calling_permissions:
                calling_permissions_item: str = calling_permissions_item_data
                calling_permissions.append(calling_permissions_item)



        default_caller_id: None | str | Unset
        if isinstance(self.default_caller_id, Unset):
            default_caller_id = UNSET
        else:
            default_caller_id = self.default_caller_id

        force_private_cli = self.force_private_cli

        force_outbound_cli = self.force_outbound_cli

        default_state: None | str | Unset
        if isinstance(self.default_state, Unset):
            default_state = UNSET
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        else:
            default_state = self.default_state

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country


        media_location_from: str | Unset = UNSET
        if not isinstance(self.media_location_from, Unset):
            media_location_from = self.media_location_from


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        suspended_by: None | str | Unset
        if isinstance(self.suspended_by, Unset):
            suspended_by = UNSET
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        else:
            suspended_by = self.suspended_by

        called_number_format: str | Unset = UNSET
        if not isinstance(self.called_number_format, Unset):
            called_number_format = self.called_number_format


        caller_number_format: str | Unset = UNSET
        if not isinstance(self.caller_number_format, Unset):
            caller_number_format = self.caller_number_format


        provisioning_state: str | Unset = UNSET
        if not isinstance(self.provisioning_state, Unset):
            provisioning_state = self.provisioning_state


        provisioned_at: None | str | Unset
        if isinstance(self.provisioned_at, Unset):
            provisioned_at = UNSET
        elif isinstance(self.provisioned_at, datetime.datetime):
            provisioned_at = self.provisioned_at.isoformat()
        else:
            provisioned_at = self.provisioned_at

        international_hold: dict[str, Any] | None | Unset
        if isinstance(self.international_hold, Unset):
            international_hold = UNSET
        elif isinstance(self.international_hold, SipTrunkInternationalHoldType0):
            international_hold = self.international_hold.to_dict()
        else:
            international_hold = self.international_hold

        pending_plan_change: dict[str, Any] | None | Unset
        if isinstance(self.pending_plan_change, Unset):
            pending_plan_change = UNSET
        elif isinstance(self.pending_plan_change, SipTrunkPendingPlanChangeType0):
            pending_plan_change = self.pending_plan_change.to_dict()
        else:
            pending_plan_change = self.pending_plan_change

        booked_change: dict[str, Any] | None | Unset
        if isinstance(self.booked_change, Unset):
            booked_change = UNSET
        elif isinstance(self.booked_change, BookedChangeRefType0):
            booked_change = self.booked_change.to_dict()
        else:
            booked_change = self.booked_change

        connection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection, Unset):
            connection = self.connection.to_dict()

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

        allowed_countries: list[str] | None | Unset
        if isinstance(self.allowed_countries, Unset):
            allowed_countries = UNSET
        elif isinstance(self.allowed_countries, list):
            allowed_countries = self.allowed_countries


        else:
            allowed_countries = self.allowed_countries

        effective_allowed_countries: list[str] | Unset = UNSET
        if not isinstance(self.effective_allowed_countries, Unset):
            effective_allowed_countries = self.effective_allowed_countries



        follows_account_list = self.follows_account_list

        daily_spend_cap_ex_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_ex_gst, Unset):
            daily_spend_cap_ex_gst = UNSET
        else:
            daily_spend_cap_ex_gst = self.daily_spend_cap_ex_gst

        daily_spend_cap_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_gst, Unset):
            daily_spend_cap_gst = UNSET
        else:
            daily_spend_cap_gst = self.daily_spend_cap_gst

        daily_spend_cap_inc_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_inc_gst, Unset):
            daily_spend_cap_inc_gst = UNSET
        else:
            daily_spend_cap_inc_gst = self.daily_spend_cap_inc_gst

        spend_today_ex_gst = self.spend_today_ex_gst

        spend_today_gst = self.spend_today_gst

        spend_today_inc_gst = self.spend_today_inc_gst

        spend_cap_held = self.spend_cap_held

        spend_cap_releases_at: None | str | Unset
        if isinstance(self.spend_cap_releases_at, Unset):
            spend_cap_releases_at = UNSET
        elif isinstance(self.spend_cap_releases_at, datetime.datetime):
            spend_cap_releases_at = self.spend_cap_releases_at.isoformat()
        else:
            spend_cap_releases_at = self.spend_cap_releases_at

        international_daily_spend_cap_ex_gst: None | str | Unset
        if isinstance(self.international_daily_spend_cap_ex_gst, Unset):
            international_daily_spend_cap_ex_gst = UNSET
        else:
            international_daily_spend_cap_ex_gst = self.international_daily_spend_cap_ex_gst

        international_daily_spend_cap_gst: None | str | Unset
        if isinstance(self.international_daily_spend_cap_gst, Unset):
            international_daily_spend_cap_gst = UNSET
        else:
            international_daily_spend_cap_gst = self.international_daily_spend_cap_gst

        international_daily_spend_cap_inc_gst: None | str | Unset
        if isinstance(self.international_daily_spend_cap_inc_gst, Unset):
            international_daily_spend_cap_inc_gst = UNSET
        else:
            international_daily_spend_cap_inc_gst = self.international_daily_spend_cap_inc_gst

        international_spend_today_ex_gst = self.international_spend_today_ex_gst

        international_spend_today_gst = self.international_spend_today_gst

        international_spend_today_inc_gst = self.international_spend_today_inc_gst

        international_spend_cap_held = self.international_spend_cap_held

        international_spend_cap_releases_at: None | str | Unset
        if isinstance(self.international_spend_cap_releases_at, Unset):
            international_spend_cap_releases_at = UNSET
        elif isinstance(self.international_spend_cap_releases_at, datetime.datetime):
            international_spend_cap_releases_at = self.international_spend_cap_releases_at.isoformat()
        else:
            international_spend_cap_releases_at = self.international_spend_cap_releases_at

        currency: str | Unset = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency


        ips: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ips, Unset):
            ips = []
            for ips_item_data in self.ips:
                ips_item = ips_item_data.to_dict()
                ips.append(ips_item)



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

        sip_password = self.sip_password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if auth_method is not UNSET:
            field_dict["authMethod"] = auth_method
        if sip_username is not UNSET:
            field_dict["sipUsername"] = sip_username
        if sip_domain is not UNSET:
            field_dict["sipDomain"] = sip_domain
        if type_ is not UNSET:
            field_dict["type"] = type_
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if channels is not UNSET:
            field_dict["channels"] = channels
        if max_inbound is not UNSET:
            field_dict["maxInbound"] = max_inbound
        if max_outbound is not UNSET:
            field_dict["maxOutbound"] = max_outbound
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if cps_limit is not UNSET:
            field_dict["cpsLimit"] = cps_limit
        if fax_enabled is not UNSET:
            field_dict["faxEnabled"] = fax_enabled
        if active_calls is not UNSET:
            field_dict["activeCalls"] = active_calls
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if recording_retention is not UNSET:
            field_dict["recordingRetention"] = recording_retention
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if force_outbound_cli is not UNSET:
            field_dict["forceOutboundCli"] = force_outbound_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if country is not UNSET:
            field_dict["country"] = country
        if media_location_from is not UNSET:
            field_dict["mediaLocationFrom"] = media_location_from
        if status is not UNSET:
            field_dict["status"] = status
        if suspended_by is not UNSET:
            field_dict["suspendedBy"] = suspended_by
        if called_number_format is not UNSET:
            field_dict["calledNumberFormat"] = called_number_format
        if caller_number_format is not UNSET:
            field_dict["callerNumberFormat"] = caller_number_format
        if provisioning_state is not UNSET:
            field_dict["provisioningState"] = provisioning_state
        if provisioned_at is not UNSET:
            field_dict["provisionedAt"] = provisioned_at
        if international_hold is not UNSET:
            field_dict["internationalHold"] = international_hold
        if pending_plan_change is not UNSET:
            field_dict["pendingPlanChange"] = pending_plan_change
        if booked_change is not UNSET:
            field_dict["bookedChange"] = booked_change
        if connection is not UNSET:
            field_dict["connection"] = connection
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if effective_allowed_countries is not UNSET:
            field_dict["effectiveAllowedCountries"] = effective_allowed_countries
        if follows_account_list is not UNSET:
            field_dict["followsAccountList"] = follows_account_list
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst
        if daily_spend_cap_gst is not UNSET:
            field_dict["dailySpendCapGst"] = daily_spend_cap_gst
        if daily_spend_cap_inc_gst is not UNSET:
            field_dict["dailySpendCapIncGst"] = daily_spend_cap_inc_gst
        if spend_today_ex_gst is not UNSET:
            field_dict["spendTodayExGst"] = spend_today_ex_gst
        if spend_today_gst is not UNSET:
            field_dict["spendTodayGst"] = spend_today_gst
        if spend_today_inc_gst is not UNSET:
            field_dict["spendTodayIncGst"] = spend_today_inc_gst
        if spend_cap_held is not UNSET:
            field_dict["spendCapHeld"] = spend_cap_held
        if spend_cap_releases_at is not UNSET:
            field_dict["spendCapReleasesAt"] = spend_cap_releases_at
        if international_daily_spend_cap_ex_gst is not UNSET:
            field_dict["internationalDailySpendCapExGst"] = international_daily_spend_cap_ex_gst
        if international_daily_spend_cap_gst is not UNSET:
            field_dict["internationalDailySpendCapGst"] = international_daily_spend_cap_gst
        if international_daily_spend_cap_inc_gst is not UNSET:
            field_dict["internationalDailySpendCapIncGst"] = international_daily_spend_cap_inc_gst
        if international_spend_today_ex_gst is not UNSET:
            field_dict["internationalSpendTodayExGst"] = international_spend_today_ex_gst
        if international_spend_today_gst is not UNSET:
            field_dict["internationalSpendTodayGst"] = international_spend_today_gst
        if international_spend_today_inc_gst is not UNSET:
            field_dict["internationalSpendTodayIncGst"] = international_spend_today_inc_gst
        if international_spend_cap_held is not UNSET:
            field_dict["internationalSpendCapHeld"] = international_spend_cap_held
        if international_spend_cap_releases_at is not UNSET:
            field_dict["internationalSpendCapReleasesAt"] = international_spend_cap_releases_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if ips is not UNSET:
            field_dict["ips"] = ips
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if sip_password is not UNSET:
            field_dict["sipPassword"] = sip_password

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        from ..models.connection_details import ConnectionDetails # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.sip_trunk_international_hold_type_0 import SipTrunkInternationalHoldType0 # noqa: PLC0415
        from ..models.sip_trunk_pending_plan_change_type_0 import SipTrunkPendingPlanChangeType0 # noqa: PLC0415
        from ..models.trunk_ip_entry import TrunkIpEntry # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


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




        _auth_method = d.pop("authMethod", UNSET)
        auth_method: SipTrunkAuthMethod | Unset
        if isinstance(_auth_method,  Unset):
            auth_method = UNSET
        else:
            auth_method = check_sip_trunk_auth_method(_auth_method)




        def _parse_sip_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sip_username = _parse_sip_username(d.pop("sipUsername", UNSET))


        sip_domain = d.pop("sipDomain", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SipTrunkType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_sip_trunk_type(_type_)




        product_sku = d.pop("productSku", UNSET)

        def _parse_channels(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        channels = _parse_channels(d.pop("channels", UNSET))


        def _parse_max_inbound(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_inbound = _parse_max_inbound(d.pop("maxInbound", UNSET))


        def _parse_max_outbound(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_outbound = _parse_max_outbound(d.pop("maxOutbound", UNSET))


        def _parse_max_international(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_international = _parse_max_international(d.pop("maxInternational", UNSET))


        cps_limit = d.pop("cpsLimit", UNSET)

        fax_enabled = d.pop("faxEnabled", UNSET)

        active_calls = d.pop("activeCalls", UNSET)

        recording_enabled = d.pop("recordingEnabled", UNSET)

        _recording_retention = d.pop("recordingRetention", UNSET)
        recording_retention: RecordingRetention | Unset
        if isinstance(_recording_retention,  Unset):
            recording_retention = UNSET
        else:
            recording_retention = check_recording_retention(_recording_retention)




        _calling_permissions = d.pop("callingPermissions", UNSET)
        calling_permissions: list[CallingPermission] | Unset = UNSET
        if _calling_permissions is not UNSET:
            calling_permissions = []
            for calling_permissions_item_data in _calling_permissions:
                calling_permissions_item = check_calling_permission(calling_permissions_item_data)



                calling_permissions.append(calling_permissions_item)


        def _parse_default_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_caller_id = _parse_default_caller_id(d.pop("defaultCallerId", UNSET))


        force_private_cli = d.pop("forcePrivateCli", UNSET)

        force_outbound_cli = d.pop("forceOutboundCli", UNSET)

        def _parse_default_state(data: object) -> None | SipTrunkDefaultStateType1 | SipTrunkDefaultStateType2Type1 | SipTrunkDefaultStateType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_sip_trunk_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_sip_trunk_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_sip_trunk_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipTrunkDefaultStateType1 | SipTrunkDefaultStateType2Type1 | SipTrunkDefaultStateType3Type1 | Unset, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        _country = d.pop("country", UNSET)
        country: SipTrunkCountry | Unset
        if isinstance(_country,  Unset):
            country = UNSET
        else:
            country = check_sip_trunk_country(_country)




        _media_location_from = d.pop("mediaLocationFrom", UNSET)
        media_location_from: SipTrunkMediaLocationFrom | Unset
        if isinstance(_media_location_from,  Unset):
            media_location_from = UNSET
        else:
            media_location_from = check_sip_trunk_media_location_from(_media_location_from)




        _status = d.pop("status", UNSET)
        status: SipTrunkStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_sip_trunk_status(_status)




        def _parse_suspended_by(data: object) -> None | SipTrunkSuspendedByType1 | SipTrunkSuspendedByType2Type1 | SipTrunkSuspendedByType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_1 = check_sip_trunk_suspended_by_type_1(data)



                return suspended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_2_type_1 = check_sip_trunk_suspended_by_type_2_type_1(data)



                return suspended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_3_type_1 = check_sip_trunk_suspended_by_type_3_type_1(data)



                return suspended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipTrunkSuspendedByType1 | SipTrunkSuspendedByType2Type1 | SipTrunkSuspendedByType3Type1 | Unset, data)

        suspended_by = _parse_suspended_by(d.pop("suspendedBy", UNSET))


        _called_number_format = d.pop("calledNumberFormat", UNSET)
        called_number_format: TrunkNumberFormat | Unset
        if isinstance(_called_number_format,  Unset):
            called_number_format = UNSET
        else:
            called_number_format = check_trunk_number_format(_called_number_format)




        _caller_number_format = d.pop("callerNumberFormat", UNSET)
        caller_number_format: TrunkNumberFormat | Unset
        if isinstance(_caller_number_format,  Unset):
            caller_number_format = UNSET
        else:
            caller_number_format = check_trunk_number_format(_caller_number_format)




        _provisioning_state = d.pop("provisioningState", UNSET)
        provisioning_state: SipTrunkProvisioningState | Unset
        if isinstance(_provisioning_state,  Unset):
            provisioning_state = UNSET
        else:
            provisioning_state = check_sip_trunk_provisioning_state(_provisioning_state)




        def _parse_provisioned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provisioned_at_type_0 = datetime.datetime.fromisoformat(data)



                return provisioned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        provisioned_at = _parse_provisioned_at(d.pop("provisionedAt", UNSET))


        def _parse_international_hold(data: object) -> None | SipTrunkInternationalHoldType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                international_hold_type_0 = SipTrunkInternationalHoldType0.from_dict(data)



                return international_hold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipTrunkInternationalHoldType0 | Unset, data)

        international_hold = _parse_international_hold(d.pop("internationalHold", UNSET))


        def _parse_pending_plan_change(data: object) -> None | SipTrunkPendingPlanChangeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_plan_change_type_0 = SipTrunkPendingPlanChangeType0.from_dict(data)



                return pending_plan_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipTrunkPendingPlanChangeType0 | Unset, data)

        pending_plan_change = _parse_pending_plan_change(d.pop("pendingPlanChange", UNSET))


        def _parse_booked_change(data: object) -> BookedChangeRefType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_booked_change_ref_type_0 = BookedChangeRefType0.from_dict(data)



                return componentsschemas_booked_change_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookedChangeRefType0 | None | Unset, data)

        booked_change = _parse_booked_change(d.pop("bookedChange", UNSET))


        _connection = d.pop("connection", UNSET)
        connection: ConnectionDetails | Unset
        if isinstance(_connection,  Unset):
            connection = UNSET
        else:
            connection = ConnectionDetails.from_dict(_connection)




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


        def _parse_allowed_countries(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_countries_type_0 = cast(list[str], data)

                return allowed_countries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_countries = _parse_allowed_countries(d.pop("allowedCountries", UNSET))


        effective_allowed_countries = cast(list[str], d.pop("effectiveAllowedCountries", UNSET))


        follows_account_list = d.pop("followsAccountList", UNSET)

        def _parse_daily_spend_cap_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_ex_gst = _parse_daily_spend_cap_ex_gst(d.pop("dailySpendCapExGst", UNSET))


        def _parse_daily_spend_cap_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_gst = _parse_daily_spend_cap_gst(d.pop("dailySpendCapGst", UNSET))


        def _parse_daily_spend_cap_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_inc_gst = _parse_daily_spend_cap_inc_gst(d.pop("dailySpendCapIncGst", UNSET))


        spend_today_ex_gst = d.pop("spendTodayExGst", UNSET)

        spend_today_gst = d.pop("spendTodayGst", UNSET)

        spend_today_inc_gst = d.pop("spendTodayIncGst", UNSET)

        spend_cap_held = d.pop("spendCapHeld", UNSET)

        def _parse_spend_cap_releases_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                spend_cap_releases_at_type_0 = datetime.datetime.fromisoformat(data)



                return spend_cap_releases_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        spend_cap_releases_at = _parse_spend_cap_releases_at(d.pop("spendCapReleasesAt", UNSET))


        def _parse_international_daily_spend_cap_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        international_daily_spend_cap_ex_gst = _parse_international_daily_spend_cap_ex_gst(d.pop("internationalDailySpendCapExGst", UNSET))


        def _parse_international_daily_spend_cap_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        international_daily_spend_cap_gst = _parse_international_daily_spend_cap_gst(d.pop("internationalDailySpendCapGst", UNSET))


        def _parse_international_daily_spend_cap_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        international_daily_spend_cap_inc_gst = _parse_international_daily_spend_cap_inc_gst(d.pop("internationalDailySpendCapIncGst", UNSET))


        international_spend_today_ex_gst = d.pop("internationalSpendTodayExGst", UNSET)

        international_spend_today_gst = d.pop("internationalSpendTodayGst", UNSET)

        international_spend_today_inc_gst = d.pop("internationalSpendTodayIncGst", UNSET)

        international_spend_cap_held = d.pop("internationalSpendCapHeld", UNSET)

        def _parse_international_spend_cap_releases_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                international_spend_cap_releases_at_type_0 = datetime.datetime.fromisoformat(data)



                return international_spend_cap_releases_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        international_spend_cap_releases_at = _parse_international_spend_cap_releases_at(d.pop("internationalSpendCapReleasesAt", UNSET))


        _currency = d.pop("currency", UNSET)
        currency: SipTrunkCurrency | Unset
        if isinstance(_currency,  Unset):
            currency = UNSET
        else:
            currency = check_sip_trunk_currency(_currency)




        _ips = d.pop("ips", UNSET)
        ips: list[TrunkIpEntry] | Unset = UNSET
        if _ips is not UNSET:
            ips = []
            for ips_item_data in _ips:
                ips_item = TrunkIpEntry.from_dict(ips_item_data)



                ips.append(ips_item)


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


        sip_password = d.pop("sipPassword", UNSET)

        create_trunk_response_201_result_type_0 = cls(
            id=id,
            name=name,
            description=description,
            external_ref=external_ref,
            metadata=metadata,
            auth_method=auth_method,
            sip_username=sip_username,
            sip_domain=sip_domain,
            type_=type_,
            product_sku=product_sku,
            channels=channels,
            max_inbound=max_inbound,
            max_outbound=max_outbound,
            max_international=max_international,
            cps_limit=cps_limit,
            fax_enabled=fax_enabled,
            active_calls=active_calls,
            recording_enabled=recording_enabled,
            recording_retention=recording_retention,
            calling_permissions=calling_permissions,
            default_caller_id=default_caller_id,
            force_private_cli=force_private_cli,
            force_outbound_cli=force_outbound_cli,
            default_state=default_state,
            country=country,
            media_location_from=media_location_from,
            status=status,
            suspended_by=suspended_by,
            called_number_format=called_number_format,
            caller_number_format=caller_number_format,
            provisioning_state=provisioning_state,
            provisioned_at=provisioned_at,
            international_hold=international_hold,
            pending_plan_change=pending_plan_change,
            booked_change=booked_change,
            connection=connection,
            brand=brand,
            end_user=end_user,
            allowed_countries=allowed_countries,
            effective_allowed_countries=effective_allowed_countries,
            follows_account_list=follows_account_list,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
            daily_spend_cap_gst=daily_spend_cap_gst,
            daily_spend_cap_inc_gst=daily_spend_cap_inc_gst,
            spend_today_ex_gst=spend_today_ex_gst,
            spend_today_gst=spend_today_gst,
            spend_today_inc_gst=spend_today_inc_gst,
            spend_cap_held=spend_cap_held,
            spend_cap_releases_at=spend_cap_releases_at,
            international_daily_spend_cap_ex_gst=international_daily_spend_cap_ex_gst,
            international_daily_spend_cap_gst=international_daily_spend_cap_gst,
            international_daily_spend_cap_inc_gst=international_daily_spend_cap_inc_gst,
            international_spend_today_ex_gst=international_spend_today_ex_gst,
            international_spend_today_gst=international_spend_today_gst,
            international_spend_today_inc_gst=international_spend_today_inc_gst,
            international_spend_cap_held=international_spend_cap_held,
            international_spend_cap_releases_at=international_spend_cap_releases_at,
            currency=currency,
            ips=ips,
            created_at=created_at,
            updated_at=updated_at,
            sip_password=sip_password,
        )


        create_trunk_response_201_result_type_0.additional_properties = d
        return create_trunk_response_201_result_type_0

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
