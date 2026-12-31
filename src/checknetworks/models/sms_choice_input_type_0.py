from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_choice_input_type_0_method_type_1 import check_sms_choice_input_type_0_method_type_1
from ..models.sms_choice_input_type_0_method_type_1 import SmsChoiceInputType0MethodType1
from ..models.sms_choice_input_type_0_method_type_2_type_1 import check_sms_choice_input_type_0_method_type_2_type_1
from ..models.sms_choice_input_type_0_method_type_2_type_1 import SmsChoiceInputType0MethodType2Type1
from ..models.sms_choice_input_type_0_method_type_3_type_1 import check_sms_choice_input_type_0_method_type_3_type_1
from ..models.sms_choice_input_type_0_method_type_3_type_1 import SmsChoiceInputType0MethodType3Type1
from ..models.sms_choice_input_type_0_teams_mode_type_1 import check_sms_choice_input_type_0_teams_mode_type_1
from ..models.sms_choice_input_type_0_teams_mode_type_1 import SmsChoiceInputType0TeamsModeType1
from ..models.sms_choice_input_type_0_teams_mode_type_2_type_1 import check_sms_choice_input_type_0_teams_mode_type_2_type_1
from ..models.sms_choice_input_type_0_teams_mode_type_2_type_1 import SmsChoiceInputType0TeamsModeType2Type1
from ..models.sms_choice_input_type_0_teams_mode_type_3_type_1 import check_sms_choice_input_type_0_teams_mode_type_3_type_1
from ..models.sms_choice_input_type_0_teams_mode_type_3_type_1 import SmsChoiceInputType0TeamsModeType3Type1
from ..models.sms_choice_input_type_0_vendor_type_1 import check_sms_choice_input_type_0_vendor_type_1
from ..models.sms_choice_input_type_0_vendor_type_1 import SmsChoiceInputType0VendorType1
from ..models.sms_choice_input_type_0_vendor_type_2_type_1 import check_sms_choice_input_type_0_vendor_type_2_type_1
from ..models.sms_choice_input_type_0_vendor_type_2_type_1 import SmsChoiceInputType0VendorType2Type1
from ..models.sms_choice_input_type_0_vendor_type_3_type_1 import check_sms_choice_input_type_0_vendor_type_3_type_1
from ..models.sms_choice_input_type_0_vendor_type_3_type_1 import SmsChoiceInputType0VendorType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SmsChoiceInputType0")



@_attrs_define
class SmsChoiceInputType0:
    """ Where a mobile number's inbound SMS go once it is live, with the fields and rules of `smsDelivery` on `PATCH
    /numbers/{number}`. We check it now, keep it, and set it on the number when it is live. Left out, or `method: null`,
    messages are received and stored but not forwarded. For Australian mobile numbers only: a method for any other
    number is a `422`.

        Attributes:
            method (None | SmsChoiceInputType0MethodType1 | SmsChoiceInputType0MethodType2Type1 |
                SmsChoiceInputType0MethodType3Type1 | Unset): `teams` needs no `destination`. Link the Teams user or channel on
                the number once it is live, with `/numbers/{number}/teams-links`.
            vendor (None | SmsChoiceInputType0VendorType1 | SmsChoiceInputType0VendorType2Type1 |
                SmsChoiceInputType0VendorType3Type1 | Unset): The webhook payload shape. It is `generic` when you leave it out.
            destination (None | str | Unset): The webhook URL, a public HTTPS address, or the email address.
            secret (None | str | Unset): The signing secret. Required for `yeastar`. For `generic` and `3cx`, we generate
                one when you leave it out and return it once, as `result.smsDelivery.secret` in this answer. A retry with the
                same `Idempotency-Key` returns it again for 24 hours only, then answers `410`.
            teams_mode (None | SmsChoiceInputType0TeamsModeType1 | SmsChoiceInputType0TeamsModeType2Type1 |
                SmsChoiceInputType0TeamsModeType3Type1 | Unset): For `teams`: `single` for one Teams user, `shared` for any
                number of users. Team channels can be linked in both.
            teams_confirmed (bool | Unset): For `teams`, and required as `true` to choose it: you understand the text of
                messages to and from this number passes through Microsoft's Bot Framework service to reach Microsoft Teams, and
                that Microsoft may process it outside Australia. We record who confirmed it and when. It is never returned.
     """

    method: None | SmsChoiceInputType0MethodType1 | SmsChoiceInputType0MethodType2Type1 | SmsChoiceInputType0MethodType3Type1 | Unset = UNSET
    vendor: None | SmsChoiceInputType0VendorType1 | SmsChoiceInputType0VendorType2Type1 | SmsChoiceInputType0VendorType3Type1 | Unset = UNSET
    destination: None | str | Unset = UNSET
    secret: None | str | Unset = UNSET
    teams_mode: None | SmsChoiceInputType0TeamsModeType1 | SmsChoiceInputType0TeamsModeType2Type1 | SmsChoiceInputType0TeamsModeType3Type1 | Unset = UNSET
    teams_confirmed: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        elif isinstance(self.method, str):
            method = self.method
        elif isinstance(self.method, str):
            method = self.method
        elif isinstance(self.method, str):
            method = self.method
        else:
            method = self.method

        vendor: None | str | Unset
        if isinstance(self.vendor, Unset):
            vendor = UNSET
        elif isinstance(self.vendor, str):
            vendor = self.vendor
        elif isinstance(self.vendor, str):
            vendor = self.vendor
        elif isinstance(self.vendor, str):
            vendor = self.vendor
        else:
            vendor = self.vendor

        destination: None | str | Unset
        if isinstance(self.destination, Unset):
            destination = UNSET
        else:
            destination = self.destination

        secret: None | str | Unset
        if isinstance(self.secret, Unset):
            secret = UNSET
        else:
            secret = self.secret

        teams_mode: None | str | Unset
        if isinstance(self.teams_mode, Unset):
            teams_mode = UNSET
        elif isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        elif isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        elif isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        else:
            teams_mode = self.teams_mode

        teams_confirmed = self.teams_confirmed


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if method is not UNSET:
            field_dict["method"] = method
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if destination is not UNSET:
            field_dict["destination"] = destination
        if secret is not UNSET:
            field_dict["secret"] = secret
        if teams_mode is not UNSET:
            field_dict["teamsMode"] = teams_mode
        if teams_confirmed is not UNSET:
            field_dict["teamsConfirmed"] = teams_confirmed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_method(data: object) -> None | SmsChoiceInputType0MethodType1 | SmsChoiceInputType0MethodType2Type1 | SmsChoiceInputType0MethodType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_1 = check_sms_choice_input_type_0_method_type_1(data)



                return method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_2_type_1 = check_sms_choice_input_type_0_method_type_2_type_1(data)



                return method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_3_type_1 = check_sms_choice_input_type_0_method_type_3_type_1(data)



                return method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0MethodType1 | SmsChoiceInputType0MethodType2Type1 | SmsChoiceInputType0MethodType3Type1 | Unset, data)

        method = _parse_method(d.pop("method", UNSET))


        def _parse_vendor(data: object) -> None | SmsChoiceInputType0VendorType1 | SmsChoiceInputType0VendorType2Type1 | SmsChoiceInputType0VendorType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_1 = check_sms_choice_input_type_0_vendor_type_1(data)



                return vendor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_2_type_1 = check_sms_choice_input_type_0_vendor_type_2_type_1(data)



                return vendor_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_3_type_1 = check_sms_choice_input_type_0_vendor_type_3_type_1(data)



                return vendor_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0VendorType1 | SmsChoiceInputType0VendorType2Type1 | SmsChoiceInputType0VendorType3Type1 | Unset, data)

        vendor = _parse_vendor(d.pop("vendor", UNSET))


        def _parse_destination(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination = _parse_destination(d.pop("destination", UNSET))


        def _parse_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secret = _parse_secret(d.pop("secret", UNSET))


        def _parse_teams_mode(data: object) -> None | SmsChoiceInputType0TeamsModeType1 | SmsChoiceInputType0TeamsModeType2Type1 | SmsChoiceInputType0TeamsModeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_1 = check_sms_choice_input_type_0_teams_mode_type_1(data)



                return teams_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_2_type_1 = check_sms_choice_input_type_0_teams_mode_type_2_type_1(data)



                return teams_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_3_type_1 = check_sms_choice_input_type_0_teams_mode_type_3_type_1(data)



                return teams_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0TeamsModeType1 | SmsChoiceInputType0TeamsModeType2Type1 | SmsChoiceInputType0TeamsModeType3Type1 | Unset, data)

        teams_mode = _parse_teams_mode(d.pop("teamsMode", UNSET))


        teams_confirmed = d.pop("teamsConfirmed", UNSET)

        sms_choice_input_type_0 = cls(
            method=method,
            vendor=vendor,
            destination=destination,
            secret=secret,
            teams_mode=teams_mode,
            teams_confirmed=teams_confirmed,
        )

        return sms_choice_input_type_0

