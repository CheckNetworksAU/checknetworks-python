from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cdr_direction_type_1 import CdrDirectionType1
from ..models.cdr_direction_type_1 import check_cdr_direction_type_1
from ..models.cdr_direction_type_2_type_1 import CdrDirectionType2Type1
from ..models.cdr_direction_type_2_type_1 import check_cdr_direction_type_2_type_1
from ..models.cdr_direction_type_3_type_1 import CdrDirectionType3Type1
from ..models.cdr_direction_type_3_type_1 import check_cdr_direction_type_3_type_1
from ..models.cdr_disposition_type_1 import CdrDispositionType1
from ..models.cdr_disposition_type_1 import check_cdr_disposition_type_1
from ..models.cdr_disposition_type_2_type_1 import CdrDispositionType2Type1
from ..models.cdr_disposition_type_2_type_1 import check_cdr_disposition_type_2_type_1
from ..models.cdr_disposition_type_3_type_1 import CdrDispositionType3Type1
from ..models.cdr_disposition_type_3_type_1 import check_cdr_disposition_type_3_type_1
from ..models.cdr_origin_type_1 import CdrOriginType1
from ..models.cdr_origin_type_1 import check_cdr_origin_type_1
from ..models.cdr_origin_type_2_type_1 import CdrOriginType2Type1
from ..models.cdr_origin_type_2_type_1 import check_cdr_origin_type_2_type_1
from ..models.cdr_origin_type_3_type_1 import CdrOriginType3Type1
from ..models.cdr_origin_type_3_type_1 import check_cdr_origin_type_3_type_1
from ..models.cdr_trunk_type_type_1 import CdrTrunkTypeType1
from ..models.cdr_trunk_type_type_1 import check_cdr_trunk_type_type_1
from ..models.cdr_trunk_type_type_2_type_1 import CdrTrunkTypeType2Type1
from ..models.cdr_trunk_type_type_2_type_1 import check_cdr_trunk_type_type_2_type_1
from ..models.cdr_trunk_type_type_3_type_1 import CdrTrunkTypeType3Type1
from ..models.cdr_trunk_type_type_3_type_1 import check_cdr_trunk_type_type_3_type_1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.cdr_quality import CdrQuality





T = TypeVar("T", bound="Cdr")



@_attrs_define
class Cdr:
    """ One call detail record, as `GET /voice/cdrs` lists it and `GET /voice/cdrs/{cgrid}` reads it.

        Attributes:
            cgrid (str | Unset): A unique id for this call. Use it to de-duplicate, and to read one call with `GET
                /voice/cdrs/{cgrid}`. A re-rated call keeps its id.
            source (str | Unset): The originating number or SIP URI. Example: 61299999999.
            caller_id (None | str | Unset): The caller ID that was presented, digits only, as the portal shows it. Null when
                the caller withheld it or none was presented. Example: 61299999999.
            destination (str | Unset): The dialled number. Example: 61398765432.
            duration_seconds (int | Unset): Total call duration in seconds.
            cost (str | Unset): Call cost as a decimal dollar amount, without GST. Deprecated. Read `costExGst`, `costGst`
                and `costIncGst` instead. Example: 0.55.
            cost_ex_gst (str | Unset): The call's cost without GST, as rated. Example: 0.55.
            cost_gst (str | Unset): The GST on the call. `0.00` on a GST-free account. Example: 0.06.
            cost_inc_gst (str | Unset): The call's cost with GST. Example: 0.61.
            currency (str | Unset): The currency for `cost`. Example: AUD.
            rerated (bool | Unset): Whether the call was re-rated after it was first priced. A re-rated call is listed once,
                at its new price in `costExGst`, `costGst` and `costIncGst`, and counted once in the summary.
            previous_cost_ex_gst (None | str | Unset): The price before the most recent re-rate, without GST. That is the
                price the call had just before its current one. A call re-rated more than once shows only that one here. Null
                when it was not re-rated. Example: 0.60.
            previous_cost_gst (None | str | Unset): The GST on `previousCostExGst`. Null when the call was not re-rated.
                Example: 0.06.
            previous_cost_inc_gst (None | str | Unset): The price before the most recent re-rate, with GST. Null when the
                call was not re-rated. Example: 0.66.
            answered (bool | Unset): Whether the call was answered.
            setup_time (datetime.datetime | Unset): When the call was initiated.
            answer_time (datetime.datetime | None | Unset): When the call was answered. Null if unanswered.
            direction (CdrDirectionType1 | CdrDirectionType2Type1 | CdrDirectionType3Type1 | None | Unset): The call's
                direction.
            disposition (CdrDispositionType1 | CdrDispositionType2Type1 | CdrDispositionType3Type1 | None | Unset): The
                call's final state. `blocked` means the call never reached a carrier. A barred call class, a high-risk prefix,
                an account hold or insufficient credit blocks a call. It is not the same as `failed`.
            sip_cause_code (int | None | Unset): The SIP response code that ended the call, when the call reached SIP
                signalling.
            call_class (None | str | Unset): The permission class the dialled destination fell into, such as `AUMobile` or
                `International`. Example: AUMobile.
            trunk (None | str | Unset): The `sipUsername` of the trunk this call belongs to, as `GET /trunks` returns it.
                For a Teams Direct Routing service it is the service's `label`, and for a Voice API application its `id`. Null
                for a call with no trunk.
            trunk_type (CdrTrunkTypeType1 | CdrTrunkTypeType2Type1 | CdrTrunkTypeType3Type1 | None | Unset): Where to find
                `trunk`. `trunk` is at `GET /trunks/{username}`. `residentialLine` is at `GET /residential-lines/{username}`.
                `teamsDirectRouting` is at `GET /teams-direct-routing/{label}`. `voiceApplication` is at `GET
                /voice/applications/{applicationId}`. Null with no trunk.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user of the call's trunk, by its public number. We bill the call to that
                end user. Null for your own trunk or a call with no trunk.
                 Example: 100042.
            codec (None | str | Unset): The audio codec the call used, as the media server reported it. Null for a call with
                no media, such as one that was never answered. Example: PCMA.
            quality (CdrQuality | Unset): The call's media quality, as each side heard it. It, `codec` and `poorQuality` are
                in the JSON only: no CSV carries them. `callerHeard` is what the party that made the call heard. `answererHeard`
                is what the side that answered heard. Each figure is null when the call has none, for example an unanswered
                call, or a side that sent no RTCP reports.
            poor_quality (bool | Unset): True when either side heard a MOS below 3.5, where listeners start to notice the
                call's quality. The portal's Call History flags these calls as Poor. False for a call with no quality figures.
            created_at (datetime.datetime | None | Unset): When the call record was written, in UTC.
            updated_at (datetime.datetime | None | Unset): When the call record last changed, such as by a re-rate, in UTC.
            origin (CdrOriginType1 | CdrOriginType2Type1 | CdrOriginType3Type1 | None | Unset): `entra_otp` for a call we
                placed to read out an Entra MFA code, sent with `POST /otp`. Null for every other call. The code is never on the
                record.
     """

    cgrid: str | Unset = UNSET
    source: str | Unset = UNSET
    caller_id: None | str | Unset = UNSET
    destination: str | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    cost: str | Unset = UNSET
    cost_ex_gst: str | Unset = UNSET
    cost_gst: str | Unset = UNSET
    cost_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    rerated: bool | Unset = UNSET
    previous_cost_ex_gst: None | str | Unset = UNSET
    previous_cost_gst: None | str | Unset = UNSET
    previous_cost_inc_gst: None | str | Unset = UNSET
    answered: bool | Unset = UNSET
    setup_time: datetime.datetime | Unset = UNSET
    answer_time: datetime.datetime | None | Unset = UNSET
    direction: CdrDirectionType1 | CdrDirectionType2Type1 | CdrDirectionType3Type1 | None | Unset = UNSET
    disposition: CdrDispositionType1 | CdrDispositionType2Type1 | CdrDispositionType3Type1 | None | Unset = UNSET
    sip_cause_code: int | None | Unset = UNSET
    call_class: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    trunk_type: CdrTrunkTypeType1 | CdrTrunkTypeType2Type1 | CdrTrunkTypeType3Type1 | None | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    codec: None | str | Unset = UNSET
    quality: CdrQuality | Unset = UNSET
    poor_quality: bool | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    origin: CdrOriginType1 | CdrOriginType2Type1 | CdrOriginType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cdr_quality import CdrQuality # noqa: PLC0415
        cgrid = self.cgrid

        source = self.source

        caller_id: None | str | Unset
        if isinstance(self.caller_id, Unset):
            caller_id = UNSET
        else:
            caller_id = self.caller_id

        destination = self.destination

        duration_seconds = self.duration_seconds

        cost = self.cost

        cost_ex_gst = self.cost_ex_gst

        cost_gst = self.cost_gst

        cost_inc_gst = self.cost_inc_gst

        currency = self.currency

        rerated = self.rerated

        previous_cost_ex_gst: None | str | Unset
        if isinstance(self.previous_cost_ex_gst, Unset):
            previous_cost_ex_gst = UNSET
        else:
            previous_cost_ex_gst = self.previous_cost_ex_gst

        previous_cost_gst: None | str | Unset
        if isinstance(self.previous_cost_gst, Unset):
            previous_cost_gst = UNSET
        else:
            previous_cost_gst = self.previous_cost_gst

        previous_cost_inc_gst: None | str | Unset
        if isinstance(self.previous_cost_inc_gst, Unset):
            previous_cost_inc_gst = UNSET
        else:
            previous_cost_inc_gst = self.previous_cost_inc_gst

        answered = self.answered

        setup_time: str | Unset = UNSET
        if not isinstance(self.setup_time, Unset):
            setup_time = self.setup_time.isoformat()

        answer_time: None | str | Unset
        if isinstance(self.answer_time, Unset):
            answer_time = UNSET
        elif isinstance(self.answer_time, datetime.datetime):
            answer_time = self.answer_time.isoformat()
        else:
            answer_time = self.answer_time

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        else:
            direction = self.direction

        disposition: None | str | Unset
        if isinstance(self.disposition, Unset):
            disposition = UNSET
        elif isinstance(self.disposition, str):
            disposition = self.disposition
        elif isinstance(self.disposition, str):
            disposition = self.disposition
        elif isinstance(self.disposition, str):
            disposition = self.disposition
        else:
            disposition = self.disposition

        sip_cause_code: int | None | Unset
        if isinstance(self.sip_cause_code, Unset):
            sip_cause_code = UNSET
        else:
            sip_cause_code = self.sip_cause_code

        call_class: None | str | Unset
        if isinstance(self.call_class, Unset):
            call_class = UNSET
        else:
            call_class = self.call_class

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

        codec: None | str | Unset
        if isinstance(self.codec, Unset):
            codec = UNSET
        else:
            codec = self.codec

        quality: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quality, Unset):
            quality = self.quality.to_dict()

        poor_quality = self.poor_quality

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

        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        elif isinstance(self.origin, str):
            origin = self.origin
        elif isinstance(self.origin, str):
            origin = self.origin
        elif isinstance(self.origin, str):
            origin = self.origin
        else:
            origin = self.origin


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cgrid is not UNSET:
            field_dict["cgrid"] = cgrid
        if source is not UNSET:
            field_dict["source"] = source
        if caller_id is not UNSET:
            field_dict["callerId"] = caller_id
        if destination is not UNSET:
            field_dict["destination"] = destination
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if cost is not UNSET:
            field_dict["cost"] = cost
        if cost_ex_gst is not UNSET:
            field_dict["costExGst"] = cost_ex_gst
        if cost_gst is not UNSET:
            field_dict["costGst"] = cost_gst
        if cost_inc_gst is not UNSET:
            field_dict["costIncGst"] = cost_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if rerated is not UNSET:
            field_dict["rerated"] = rerated
        if previous_cost_ex_gst is not UNSET:
            field_dict["previousCostExGst"] = previous_cost_ex_gst
        if previous_cost_gst is not UNSET:
            field_dict["previousCostGst"] = previous_cost_gst
        if previous_cost_inc_gst is not UNSET:
            field_dict["previousCostIncGst"] = previous_cost_inc_gst
        if answered is not UNSET:
            field_dict["answered"] = answered
        if setup_time is not UNSET:
            field_dict["setupTime"] = setup_time
        if answer_time is not UNSET:
            field_dict["answerTime"] = answer_time
        if direction is not UNSET:
            field_dict["direction"] = direction
        if disposition is not UNSET:
            field_dict["disposition"] = disposition
        if sip_cause_code is not UNSET:
            field_dict["sipCauseCode"] = sip_cause_code
        if call_class is not UNSET:
            field_dict["callClass"] = call_class
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if trunk_type is not UNSET:
            field_dict["trunkType"] = trunk_type
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if codec is not UNSET:
            field_dict["codec"] = codec
        if quality is not UNSET:
            field_dict["quality"] = quality
        if poor_quality is not UNSET:
            field_dict["poorQuality"] = poor_quality
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if origin is not UNSET:
            field_dict["origin"] = origin

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdr_quality import CdrQuality # noqa: PLC0415
        d = dict(src_dict)
        cgrid = d.pop("cgrid", UNSET)

        source = d.pop("source", UNSET)

        def _parse_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id = _parse_caller_id(d.pop("callerId", UNSET))


        destination = d.pop("destination", UNSET)

        duration_seconds = d.pop("durationSeconds", UNSET)

        cost = d.pop("cost", UNSET)

        cost_ex_gst = d.pop("costExGst", UNSET)

        cost_gst = d.pop("costGst", UNSET)

        cost_inc_gst = d.pop("costIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        rerated = d.pop("rerated", UNSET)

        def _parse_previous_cost_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cost_ex_gst = _parse_previous_cost_ex_gst(d.pop("previousCostExGst", UNSET))


        def _parse_previous_cost_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cost_gst = _parse_previous_cost_gst(d.pop("previousCostGst", UNSET))


        def _parse_previous_cost_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cost_inc_gst = _parse_previous_cost_inc_gst(d.pop("previousCostIncGst", UNSET))


        answered = d.pop("answered", UNSET)

        _setup_time = d.pop("setupTime", UNSET)
        setup_time: datetime.datetime | Unset
        if isinstance(_setup_time,  Unset):
            setup_time = UNSET
        else:
            setup_time = datetime.datetime.fromisoformat(_setup_time)




        def _parse_answer_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answer_time_type_0 = datetime.datetime.fromisoformat(data)



                return answer_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        answer_time = _parse_answer_time(d.pop("answerTime", UNSET))


        def _parse_direction(data: object) -> CdrDirectionType1 | CdrDirectionType2Type1 | CdrDirectionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_1 = check_cdr_direction_type_1(data)



                return direction_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_2_type_1 = check_cdr_direction_type_2_type_1(data)



                return direction_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_3_type_1 = check_cdr_direction_type_3_type_1(data)



                return direction_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CdrDirectionType1 | CdrDirectionType2Type1 | CdrDirectionType3Type1 | None | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        def _parse_disposition(data: object) -> CdrDispositionType1 | CdrDispositionType2Type1 | CdrDispositionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disposition_type_1 = check_cdr_disposition_type_1(data)



                return disposition_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disposition_type_2_type_1 = check_cdr_disposition_type_2_type_1(data)



                return disposition_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disposition_type_3_type_1 = check_cdr_disposition_type_3_type_1(data)



                return disposition_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CdrDispositionType1 | CdrDispositionType2Type1 | CdrDispositionType3Type1 | None | Unset, data)

        disposition = _parse_disposition(d.pop("disposition", UNSET))


        def _parse_sip_cause_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sip_cause_code = _parse_sip_cause_code(d.pop("sipCauseCode", UNSET))


        def _parse_call_class(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        call_class = _parse_call_class(d.pop("callClass", UNSET))


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_trunk_type(data: object) -> CdrTrunkTypeType1 | CdrTrunkTypeType2Type1 | CdrTrunkTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_1 = check_cdr_trunk_type_type_1(data)



                return trunk_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_2_type_1 = check_cdr_trunk_type_type_2_type_1(data)



                return trunk_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_3_type_1 = check_cdr_trunk_type_type_3_type_1(data)



                return trunk_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CdrTrunkTypeType1 | CdrTrunkTypeType2Type1 | CdrTrunkTypeType3Type1 | None | Unset, data)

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


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_codec(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        codec = _parse_codec(d.pop("codec", UNSET))


        _quality = d.pop("quality", UNSET)
        quality: CdrQuality | Unset
        if isinstance(_quality,  Unset):
            quality = UNSET
        else:
            quality = CdrQuality.from_dict(_quality)




        poor_quality = d.pop("poorQuality", UNSET)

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


        def _parse_origin(data: object) -> CdrOriginType1 | CdrOriginType2Type1 | CdrOriginType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                origin_type_1 = check_cdr_origin_type_1(data)



                return origin_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                origin_type_2_type_1 = check_cdr_origin_type_2_type_1(data)



                return origin_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                origin_type_3_type_1 = check_cdr_origin_type_3_type_1(data)



                return origin_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CdrOriginType1 | CdrOriginType2Type1 | CdrOriginType3Type1 | None | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))


        cdr = cls(
            cgrid=cgrid,
            source=source,
            caller_id=caller_id,
            destination=destination,
            duration_seconds=duration_seconds,
            cost=cost,
            cost_ex_gst=cost_ex_gst,
            cost_gst=cost_gst,
            cost_inc_gst=cost_inc_gst,
            currency=currency,
            rerated=rerated,
            previous_cost_ex_gst=previous_cost_ex_gst,
            previous_cost_gst=previous_cost_gst,
            previous_cost_inc_gst=previous_cost_inc_gst,
            answered=answered,
            setup_time=setup_time,
            answer_time=answer_time,
            direction=direction,
            disposition=disposition,
            sip_cause_code=sip_cause_code,
            call_class=call_class,
            trunk=trunk,
            trunk_type=trunk_type,
            brand=brand,
            end_user=end_user,
            codec=codec,
            quality=quality,
            poor_quality=poor_quality,
            created_at=created_at,
            updated_at=updated_at,
            origin=origin,
        )


        cdr.additional_properties = d
        return cdr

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
