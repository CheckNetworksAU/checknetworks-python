from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_delivery_method_type_1 import check_sms_delivery_method_type_1
from ..models.sms_delivery_method_type_1 import SmsDeliveryMethodType1
from ..models.sms_delivery_method_type_2_type_1 import check_sms_delivery_method_type_2_type_1
from ..models.sms_delivery_method_type_2_type_1 import SmsDeliveryMethodType2Type1
from ..models.sms_delivery_method_type_3_type_1 import check_sms_delivery_method_type_3_type_1
from ..models.sms_delivery_method_type_3_type_1 import SmsDeliveryMethodType3Type1
from ..models.sms_delivery_teams_mode_type_1 import check_sms_delivery_teams_mode_type_1
from ..models.sms_delivery_teams_mode_type_1 import SmsDeliveryTeamsModeType1
from ..models.sms_delivery_teams_mode_type_2_type_1 import check_sms_delivery_teams_mode_type_2_type_1
from ..models.sms_delivery_teams_mode_type_2_type_1 import SmsDeliveryTeamsModeType2Type1
from ..models.sms_delivery_teams_mode_type_3_type_1 import check_sms_delivery_teams_mode_type_3_type_1
from ..models.sms_delivery_teams_mode_type_3_type_1 import SmsDeliveryTeamsModeType3Type1
from ..models.sms_delivery_vendor_type_1 import check_sms_delivery_vendor_type_1
from ..models.sms_delivery_vendor_type_1 import SmsDeliveryVendorType1
from ..models.sms_delivery_vendor_type_2_type_1 import check_sms_delivery_vendor_type_2_type_1
from ..models.sms_delivery_vendor_type_2_type_1 import SmsDeliveryVendorType2Type1
from ..models.sms_delivery_vendor_type_3_type_1 import check_sms_delivery_vendor_type_3_type_1
from ..models.sms_delivery_vendor_type_3_type_1 import SmsDeliveryVendorType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SmsDelivery")



@_attrs_define
class SmsDelivery:
    """ Where a mobile number's inbound SMS are delivered. A number with no method still receives and stores its messages
    (`GET /sms/{number}`). We just do not forward them.

    We sign every webhook request. The `X-Signature-256` header is `sha256=` followed by the hex HMAC-SHA256 of the raw
    request body, keyed with the number's secret. Compare it in constant time and reject a request that does not match.

        Attributes:
            method (None | SmsDeliveryMethodType1 | SmsDeliveryMethodType2Type1 | SmsDeliveryMethodType3Type1): How messages
                are forwarded. `teams` sends each one to the number's Microsoft Teams links (`GET /numbers/{number}/teams-
                links`). Null when they are not forwarded.
            vendor (None | SmsDeliveryVendorType1 | SmsDeliveryVendorType2Type1 | SmsDeliveryVendorType3Type1): The payload
                shape of a webhook. It is `generic`, which is our own, or `3cx` or `yeastar`. Null unless `method` is `webhook`.
            destination (None | str): The webhook URL, which is a public HTTPS address, or the email address. Null when
                `method` is `teams` or null. Example: https://pbx.example.com/sms.
            secret_set (bool): Whether a signing secret is stored. We never return the secret itself on a read.
            teams_mode (None | SmsDeliveryTeamsModeType1 | SmsDeliveryTeamsModeType2Type1 | SmsDeliveryTeamsModeType3Type1):
                For `teams`, who the number serves. `single` is one Teams user. A second user is refused until the first is
                unlinked. `shared` is any number of users, and each gets every SMS. Team channels can be linked in both. Null
                unless `method` is `teams`.
            secret (str | Unset): The new signing secret. It appears only in the answer to the `PATCH` or `PUT` that
                generated it. Store it now. We do not return it again. Example:
                9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08.
     """

    method: None | SmsDeliveryMethodType1 | SmsDeliveryMethodType2Type1 | SmsDeliveryMethodType3Type1
    vendor: None | SmsDeliveryVendorType1 | SmsDeliveryVendorType2Type1 | SmsDeliveryVendorType3Type1
    destination: None | str
    secret_set: bool
    teams_mode: None | SmsDeliveryTeamsModeType1 | SmsDeliveryTeamsModeType2Type1 | SmsDeliveryTeamsModeType3Type1
    secret: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: None | str
        if isinstance(self.method, str):
            method = self.method
        elif isinstance(self.method, str):
            method = self.method
        elif isinstance(self.method, str):
            method = self.method
        else:
            method = self.method

        vendor: None | str
        if isinstance(self.vendor, str):
            vendor = self.vendor
        elif isinstance(self.vendor, str):
            vendor = self.vendor
        elif isinstance(self.vendor, str):
            vendor = self.vendor
        else:
            vendor = self.vendor

        destination: None | str
        destination = self.destination

        secret_set = self.secret_set

        teams_mode: None | str
        if isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        elif isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        elif isinstance(self.teams_mode, str):
            teams_mode = self.teams_mode
        else:
            teams_mode = self.teams_mode

        secret = self.secret


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "vendor": vendor,
            "destination": destination,
            "secretSet": secret_set,
            "teamsMode": teams_mode,
        })
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_method(data: object) -> None | SmsDeliveryMethodType1 | SmsDeliveryMethodType2Type1 | SmsDeliveryMethodType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_1 = check_sms_delivery_method_type_1(data)



                return method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_2_type_1 = check_sms_delivery_method_type_2_type_1(data)



                return method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_3_type_1 = check_sms_delivery_method_type_3_type_1(data)



                return method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDeliveryMethodType1 | SmsDeliveryMethodType2Type1 | SmsDeliveryMethodType3Type1, data)

        method = _parse_method(d.pop("method"))


        def _parse_vendor(data: object) -> None | SmsDeliveryVendorType1 | SmsDeliveryVendorType2Type1 | SmsDeliveryVendorType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_1 = check_sms_delivery_vendor_type_1(data)



                return vendor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_2_type_1 = check_sms_delivery_vendor_type_2_type_1(data)



                return vendor_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_3_type_1 = check_sms_delivery_vendor_type_3_type_1(data)



                return vendor_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDeliveryVendorType1 | SmsDeliveryVendorType2Type1 | SmsDeliveryVendorType3Type1, data)

        vendor = _parse_vendor(d.pop("vendor"))


        def _parse_destination(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        destination = _parse_destination(d.pop("destination"))


        secret_set = d.pop("secretSet")

        def _parse_teams_mode(data: object) -> None | SmsDeliveryTeamsModeType1 | SmsDeliveryTeamsModeType2Type1 | SmsDeliveryTeamsModeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_1 = check_sms_delivery_teams_mode_type_1(data)



                return teams_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_2_type_1 = check_sms_delivery_teams_mode_type_2_type_1(data)



                return teams_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                teams_mode_type_3_type_1 = check_sms_delivery_teams_mode_type_3_type_1(data)



                return teams_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDeliveryTeamsModeType1 | SmsDeliveryTeamsModeType2Type1 | SmsDeliveryTeamsModeType3Type1, data)

        teams_mode = _parse_teams_mode(d.pop("teamsMode"))


        secret = d.pop("secret", UNSET)

        sms_delivery = cls(
            method=method,
            vendor=vendor,
            destination=destination,
            secret_set=secret_set,
            teams_mode=teams_mode,
            secret=secret,
        )


        sms_delivery.additional_properties = d
        return sms_delivery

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
