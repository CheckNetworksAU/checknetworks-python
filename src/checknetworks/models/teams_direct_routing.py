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
from ..models.teams_direct_routing_country import check_teams_direct_routing_country
from ..models.teams_direct_routing_country import TeamsDirectRoutingCountry
from ..models.teams_direct_routing_currency import check_teams_direct_routing_currency
from ..models.teams_direct_routing_currency import TeamsDirectRoutingCurrency
from ..models.teams_direct_routing_default_state_type_1 import check_teams_direct_routing_default_state_type_1
from ..models.teams_direct_routing_default_state_type_1 import TeamsDirectRoutingDefaultStateType1
from ..models.teams_direct_routing_default_state_type_2_type_1 import check_teams_direct_routing_default_state_type_2_type_1
from ..models.teams_direct_routing_default_state_type_2_type_1 import TeamsDirectRoutingDefaultStateType2Type1
from ..models.teams_direct_routing_default_state_type_3_type_1 import check_teams_direct_routing_default_state_type_3_type_1
from ..models.teams_direct_routing_default_state_type_3_type_1 import TeamsDirectRoutingDefaultStateType3Type1
from ..models.teams_direct_routing_forward_caller_id import check_teams_direct_routing_forward_caller_id
from ..models.teams_direct_routing_forward_caller_id import TeamsDirectRoutingForwardCallerId
from ..models.teams_direct_routing_status import check_teams_direct_routing_status
from ..models.teams_direct_routing_status import TeamsDirectRoutingStatus
from ..models.teams_direct_routing_suspended_by_type_1 import check_teams_direct_routing_suspended_by_type_1
from ..models.teams_direct_routing_suspended_by_type_1 import TeamsDirectRoutingSuspendedByType1
from ..models.teams_direct_routing_suspended_by_type_2_type_1 import check_teams_direct_routing_suspended_by_type_2_type_1
from ..models.teams_direct_routing_suspended_by_type_2_type_1 import TeamsDirectRoutingSuspendedByType2Type1
from ..models.teams_direct_routing_suspended_by_type_3_type_1 import check_teams_direct_routing_suspended_by_type_3_type_1
from ..models.teams_direct_routing_suspended_by_type_3_type_1 import TeamsDirectRoutingSuspendedByType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.teams_direct_routing_international_hold_type_0 import TeamsDirectRoutingInternationalHoldType0
  from ..models.teams_direct_routing_sites_item import TeamsDirectRoutingSitesItem





T = TypeVar("T", bound="TeamsDirectRouting")



@_attrs_define
class TeamsDirectRouting:
    """ 
        Attributes:
            name (str): A friendly name for the service. Example: Contoso Teams.
            label (str): The service's label, the first part of each of its domains. It is the service's identifier: every
                `/teams-direct-routing/{label}` endpoint addresses the service by it, and a number's `trunk` route names it by
                it. Labels are unique and never reused, even after a service is closed. Example: contoso.
            status (TeamsDirectRoutingStatus): The service's status. A suspended service makes and receives no calls, except
                000. It keeps billing. See `suspendedBy`. A service you close answers 404 from then on. A service we cancel
                still reads, as `cancelled`, and every change to it answers 422.
            sites (list[TeamsDirectRoutingSitesItem]): The service's domains, one per site, the preferred site first. Add
                each as a domain in Microsoft 365 and give each its own voice route in your PSTN usage, at the `priority` shown,
                so Teams uses the preferred site and fails over to the other. `verification` and `options` are on `GET /teams-
                direct-routing/{label}` only, not on the list.
            channels (int): The channel limit: the most calls the service carries at once, in and out together. Each channel
                of the limit is charged monthly. Example: 10.
            forward_caller_id (TeamsDirectRoutingForwardCallerId): The caller ID on a call Teams forwards, or rings at the
                same time, to a number outside Teams. `diverting_number`, the default, shows the Teams user's number.
                `original_caller` shows the caller's number, but only when the call came in to that user through us. Otherwise
                it shows the Teams user's number. These are the values number routing takes for a divert's `redirectCallerId`.
            numbers (list[str]): The service's live numbers, E.164 digits without the `+`.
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
            suspended_by (None | TeamsDirectRoutingSuspendedByType1 | TeamsDirectRoutingSuspendedByType2Type1 |
                TeamsDirectRoutingSuspendedByType3Type1 | Unset): Who suspended the service, while `status` is `suspended`.
                `account` means you did, in the portal or with `POST /teams-direct-routing/{label}/suspend`. You can resume it.
                `checkNetworks` means we placed a hold, for example for non-payment, or we suspended its end user. Only we lift
                it, and `POST /teams-direct-routing/{label}/resume` answers 409. Null when the service is not suspended.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user this service is for, by its public number. Null for a service that
                is your own. Example: 100042.
            default_caller_id (None | str | Unset): The caller ID, E.164 digits without the `+`, presented on calls from
                Teams that carry no number of the account's own. Null when none is set.
            force_outbound_cli (bool | Unset): Whether every outbound call presents `defaultCallerId`, whatever caller ID
                Teams sends.
            force_private_cli (bool | Unset): Whether all outbound calls present as Private/Anonymous regardless of the
                caller ID set.
            default_state (None | TeamsDirectRoutingDefaultStateType1 | TeamsDirectRoutingDefaultStateType2Type1 |
                TeamsDirectRoutingDefaultStateType3Type1 | Unset): The default registration state for this service. Null when
                none is set.
            country (TeamsDirectRoutingCountry | Unset): The service's country, as an ISO 3166 code. It decides how a number
                dialled on the service is read and which numbers are emergency calls. Every service is `AU` today. Example: AU.
            calling_permissions (list[CallingPermission] | Unset): The calling-permission classes applied to this service,
                which is its call barring. `AUEmergency` and `AUFreecall` are always listed. We never bar 000 or freecall
                numbers.
            max_international (int | None | Unset): Maximum concurrent international calls. **Null means no service-level
                limit.** The service inherits your account's cap. Setting it to `0` blocks international calling on this
                service. A limit applies only while `International` is among `callingPermissions`.
            international_hold (None | TeamsDirectRoutingInternationalHoldType0 | Unset): An international-cap hold on the
                service, or null. While it is in force we refuse the service's international calls. Calls within Australia, and
                000, still go. Raise a support ticket to have it released.
            allowed_countries (list[str] | None | Unset): This service's own list of countries it may call (ISO 3166
                alpha-2), or null when it follows your account's list. Example: ['GB'].
            effective_allowed_countries (list[str] | Unset): The countries this service's international calls may reach: its
                own list, else your account's. We refuse a call to any other country. Calls to Australia and New Zealand follow
                `callingPermissions`. High-risk destinations stay blocked whatever the list says. 000 always connects. Example:
                ['GB', 'US'].
            follows_account_list (bool | Unset): True when the service has no list of its own and follows your account's.
            recording_enabled (bool | Unset): Whether call recording is on. When it is, every call on the service is
                recorded.
            recording_retention (RecordingRetention | Unset): How long the service's call recordings are kept before they
                are deleted. `standard` keeps them for 90 days, at no charge. `1y`, `2y` and `7y` keep them for 1, 2 or 7 years,
                each a monthly add-on at your price book's price. A longer period is offered once your price book prices it.
                Cancelling the service ends the add-on and puts the period back to `standard`. Example: standard.
            daily_spend_cap_ex_gst (None | str | Unset): The service's daily spend cap, ex GST, as a dollar string. Null is
                no cap. We measure the cap on our rated cost to you for the service's outbound calls since midnight Brisbane
                time. Example: 50.00.
            daily_spend_cap_gst (None | str | Unset): The GST on the cap. Example: 5.00.
            daily_spend_cap_inc_gst (None | str | Unset): The cap with GST. Example: 55.00.
            spend_today_ex_gst (str | Unset): The service's outbound calls today, ex GST, since midnight Brisbane time. A
                call counts when it ends, so calls still up are not in it yet. Example: 12.40.
            spend_today_gst (str | Unset):  Example: 1.24.
            spend_today_inc_gst (str | Unset):  Example: 13.64.
            spend_cap_held (bool | Unset): True while the service is held for reaching its daily spend cap. We refuse its
                outbound calls, all but 000 and 1800. Inbound calls are not affected.
            spend_cap_releases_at (datetime.datetime | None | Unset): When the hold lifts by itself, the next midnight
                Brisbane time. Null when the service is not held. `POST /teams-direct-routing/{label}/spend-cap/release` lifts
                it sooner.
            international_daily_spend_cap_ex_gst (None | str | Unset): The service's daily spend cap on international calls
                alone, ex GST, as a dollar string. Null is no separate cap. It is measured as `dailySpendCapExGst` is, on
                international calls only, and both caps apply. Calls to New Zealand are not counted. Null without
                `International` among `callingPermissions`. Example: 20.00.
            international_daily_spend_cap_gst (None | str | Unset): The GST on the international cap. Example: 2.00.
            international_daily_spend_cap_inc_gst (None | str | Unset): The international cap with GST. Example: 22.00.
            international_spend_today_ex_gst (str | Unset): The service's international calls today, ex GST, since midnight
                Brisbane time. It is part of `spendTodayExGst`. A call counts when it ends. Example: 4.10.
            international_spend_today_gst (str | Unset):  Example: 0.41.
            international_spend_today_inc_gst (str | Unset):  Example: 4.51.
            international_spend_cap_held (bool | Unset): True while the service is held for reaching its international daily
                spend cap. We refuse its international calls and nothing else.
            international_spend_cap_releases_at (datetime.datetime | None | Unset): When the international hold lifts by
                itself, the next midnight Brisbane time. Null when there is none. `POST /teams-direct-routing/{label}/spend-
                cap/release` lifts it sooner.
            currency (TeamsDirectRoutingCurrency | Unset):
            numbers_routed_here (list[str] | Unset): The numbers in `numbers` whose route sends calls to this service. A
                number can be on the service, and billed there, while it is routed somewhere else.
            reachable (bool | Unset): True when either site's SBC reaches Microsoft. On `GET /teams-direct-routing/{label}`
                only.
            last_call_at (datetime.datetime | None | Unset): When the newest call from Teams on this service started. Null
                when there has been none. On `GET /teams-direct-routing/{label}` only.
            created_at (datetime.datetime | None | Unset):
     """

    name: str
    label: str
    status: TeamsDirectRoutingStatus
    sites: list[TeamsDirectRoutingSitesItem]
    channels: int
    forward_caller_id: TeamsDirectRoutingForwardCallerId
    numbers: list[str]
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    suspended_by: None | TeamsDirectRoutingSuspendedByType1 | TeamsDirectRoutingSuspendedByType2Type1 | TeamsDirectRoutingSuspendedByType3Type1 | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    default_caller_id: None | str | Unset = UNSET
    force_outbound_cli: bool | Unset = UNSET
    force_private_cli: bool | Unset = UNSET
    default_state: None | TeamsDirectRoutingDefaultStateType1 | TeamsDirectRoutingDefaultStateType2Type1 | TeamsDirectRoutingDefaultStateType3Type1 | Unset = UNSET
    country: TeamsDirectRoutingCountry | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    max_international: int | None | Unset = UNSET
    international_hold: None | TeamsDirectRoutingInternationalHoldType0 | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    effective_allowed_countries: list[str] | Unset = UNSET
    follows_account_list: bool | Unset = UNSET
    recording_enabled: bool | Unset = UNSET
    recording_retention: RecordingRetention | Unset = UNSET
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
    currency: TeamsDirectRoutingCurrency | Unset = UNSET
    numbers_routed_here: list[str] | Unset = UNSET
    reachable: bool | Unset = UNSET
    last_call_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.teams_direct_routing_international_hold_type_0 import TeamsDirectRoutingInternationalHoldType0 # noqa: PLC0415
        from ..models.teams_direct_routing_sites_item import TeamsDirectRoutingSitesItem # noqa: PLC0415
        name = self.name

        label = self.label

        status: str = self.status

        sites = []
        for sites_item_data in self.sites:
            sites_item = sites_item_data.to_dict()
            sites.append(sites_item)



        channels = self.channels

        forward_caller_id: str = self.forward_caller_id

        numbers = self.numbers



        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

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

        default_caller_id: None | str | Unset
        if isinstance(self.default_caller_id, Unset):
            default_caller_id = UNSET
        else:
            default_caller_id = self.default_caller_id

        force_outbound_cli = self.force_outbound_cli

        force_private_cli = self.force_private_cli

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


        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = []
            for calling_permissions_item_data in self.calling_permissions:
                calling_permissions_item: str = calling_permissions_item_data
                calling_permissions.append(calling_permissions_item)



        max_international: int | None | Unset
        if isinstance(self.max_international, Unset):
            max_international = UNSET
        else:
            max_international = self.max_international

        international_hold: dict[str, Any] | None | Unset
        if isinstance(self.international_hold, Unset):
            international_hold = UNSET
        elif isinstance(self.international_hold, TeamsDirectRoutingInternationalHoldType0):
            international_hold = self.international_hold.to_dict()
        else:
            international_hold = self.international_hold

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

        recording_enabled = self.recording_enabled

        recording_retention: str | Unset = UNSET
        if not isinstance(self.recording_retention, Unset):
            recording_retention = self.recording_retention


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


        numbers_routed_here: list[str] | Unset = UNSET
        if not isinstance(self.numbers_routed_here, Unset):
            numbers_routed_here = self.numbers_routed_here



        reachable = self.reachable

        last_call_at: None | str | Unset
        if isinstance(self.last_call_at, Unset):
            last_call_at = UNSET
        elif isinstance(self.last_call_at, datetime.datetime):
            last_call_at = self.last_call_at.isoformat()
        else:
            last_call_at = self.last_call_at

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "label": label,
            "status": status,
            "sites": sites,
            "channels": channels,
            "forwardCallerId": forward_caller_id,
            "numbers": numbers,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if suspended_by is not UNSET:
            field_dict["suspendedBy"] = suspended_by
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if force_outbound_cli is not UNSET:
            field_dict["forceOutboundCli"] = force_outbound_cli
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if country is not UNSET:
            field_dict["country"] = country
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if international_hold is not UNSET:
            field_dict["internationalHold"] = international_hold
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if effective_allowed_countries is not UNSET:
            field_dict["effectiveAllowedCountries"] = effective_allowed_countries
        if follows_account_list is not UNSET:
            field_dict["followsAccountList"] = follows_account_list
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if recording_retention is not UNSET:
            field_dict["recordingRetention"] = recording_retention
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
        if numbers_routed_here is not UNSET:
            field_dict["numbersRoutedHere"] = numbers_routed_here
        if reachable is not UNSET:
            field_dict["reachable"] = reachable
        if last_call_at is not UNSET:
            field_dict["lastCallAt"] = last_call_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.teams_direct_routing_international_hold_type_0 import TeamsDirectRoutingInternationalHoldType0 # noqa: PLC0415
        from ..models.teams_direct_routing_sites_item import TeamsDirectRoutingSitesItem # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        label = d.pop("label")

        status = check_teams_direct_routing_status(d.pop("status"))




        sites = []
        _sites = d.pop("sites")
        for sites_item_data in (_sites):
            sites_item = TeamsDirectRoutingSitesItem.from_dict(sites_item_data)



            sites.append(sites_item)


        channels = d.pop("channels")

        forward_caller_id = check_teams_direct_routing_forward_caller_id(d.pop("forwardCallerId"))




        numbers = cast(list[str], d.pop("numbers"))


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




        def _parse_suspended_by(data: object) -> None | TeamsDirectRoutingSuspendedByType1 | TeamsDirectRoutingSuspendedByType2Type1 | TeamsDirectRoutingSuspendedByType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_1 = check_teams_direct_routing_suspended_by_type_1(data)



                return suspended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_2_type_1 = check_teams_direct_routing_suspended_by_type_2_type_1(data)



                return suspended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_3_type_1 = check_teams_direct_routing_suspended_by_type_3_type_1(data)



                return suspended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsDirectRoutingSuspendedByType1 | TeamsDirectRoutingSuspendedByType2Type1 | TeamsDirectRoutingSuspendedByType3Type1 | Unset, data)

        suspended_by = _parse_suspended_by(d.pop("suspendedBy", UNSET))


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


        def _parse_default_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_caller_id = _parse_default_caller_id(d.pop("defaultCallerId", UNSET))


        force_outbound_cli = d.pop("forceOutboundCli", UNSET)

        force_private_cli = d.pop("forcePrivateCli", UNSET)

        def _parse_default_state(data: object) -> None | TeamsDirectRoutingDefaultStateType1 | TeamsDirectRoutingDefaultStateType2Type1 | TeamsDirectRoutingDefaultStateType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_teams_direct_routing_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_teams_direct_routing_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_teams_direct_routing_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsDirectRoutingDefaultStateType1 | TeamsDirectRoutingDefaultStateType2Type1 | TeamsDirectRoutingDefaultStateType3Type1 | Unset, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        _country = d.pop("country", UNSET)
        country: TeamsDirectRoutingCountry | Unset
        if isinstance(_country,  Unset):
            country = UNSET
        else:
            country = check_teams_direct_routing_country(_country)




        _calling_permissions = d.pop("callingPermissions", UNSET)
        calling_permissions: list[CallingPermission] | Unset = UNSET
        if _calling_permissions is not UNSET:
            calling_permissions = []
            for calling_permissions_item_data in _calling_permissions:
                calling_permissions_item = check_calling_permission(calling_permissions_item_data)



                calling_permissions.append(calling_permissions_item)


        def _parse_max_international(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_international = _parse_max_international(d.pop("maxInternational", UNSET))


        def _parse_international_hold(data: object) -> None | TeamsDirectRoutingInternationalHoldType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                international_hold_type_0 = TeamsDirectRoutingInternationalHoldType0.from_dict(data)



                return international_hold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsDirectRoutingInternationalHoldType0 | Unset, data)

        international_hold = _parse_international_hold(d.pop("internationalHold", UNSET))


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

        recording_enabled = d.pop("recordingEnabled", UNSET)

        _recording_retention = d.pop("recordingRetention", UNSET)
        recording_retention: RecordingRetention | Unset
        if isinstance(_recording_retention,  Unset):
            recording_retention = UNSET
        else:
            recording_retention = check_recording_retention(_recording_retention)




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
        currency: TeamsDirectRoutingCurrency | Unset
        if isinstance(_currency,  Unset):
            currency = UNSET
        else:
            currency = check_teams_direct_routing_currency(_currency)




        numbers_routed_here = cast(list[str], d.pop("numbersRoutedHere", UNSET))


        reachable = d.pop("reachable", UNSET)

        def _parse_last_call_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_call_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_call_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_call_at = _parse_last_call_at(d.pop("lastCallAt", UNSET))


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


        teams_direct_routing = cls(
            name=name,
            label=label,
            status=status,
            sites=sites,
            channels=channels,
            forward_caller_id=forward_caller_id,
            numbers=numbers,
            external_ref=external_ref,
            metadata=metadata,
            suspended_by=suspended_by,
            brand=brand,
            end_user=end_user,
            default_caller_id=default_caller_id,
            force_outbound_cli=force_outbound_cli,
            force_private_cli=force_private_cli,
            default_state=default_state,
            country=country,
            calling_permissions=calling_permissions,
            max_international=max_international,
            international_hold=international_hold,
            allowed_countries=allowed_countries,
            effective_allowed_countries=effective_allowed_countries,
            follows_account_list=follows_account_list,
            recording_enabled=recording_enabled,
            recording_retention=recording_retention,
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
            numbers_routed_here=numbers_routed_here,
            reachable=reachable,
            last_call_at=last_call_at,
            created_at=created_at,
        )


        teams_direct_routing.additional_properties = d
        return teams_direct_routing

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
