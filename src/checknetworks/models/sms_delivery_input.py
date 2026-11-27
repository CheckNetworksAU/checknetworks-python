from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_delivery_input_method_type_1 import check_sms_delivery_input_method_type_1
from ..models.sms_delivery_input_method_type_1 import SmsDeliveryInputMethodType1
from ..models.sms_delivery_input_method_type_2_type_1 import check_sms_delivery_input_method_type_2_type_1
from ..models.sms_delivery_input_method_type_2_type_1 import SmsDeliveryInputMethodType2Type1
from ..models.sms_delivery_input_method_type_3_type_1 import check_sms_delivery_input_method_type_3_type_1
from ..models.sms_delivery_input_method_type_3_type_1 import SmsDeliveryInputMethodType3Type1
from ..models.sms_delivery_input_vendor_type_1 import check_sms_delivery_input_vendor_type_1
from ..models.sms_delivery_input_vendor_type_1 import SmsDeliveryInputVendorType1
from ..models.sms_delivery_input_vendor_type_2_type_1 import check_sms_delivery_input_vendor_type_2_type_1
from ..models.sms_delivery_input_vendor_type_2_type_1 import SmsDeliveryInputVendorType2Type1
from ..models.sms_delivery_input_vendor_type_3_type_1 import check_sms_delivery_input_vendor_type_3_type_1
from ..models.sms_delivery_input_vendor_type_3_type_1 import SmsDeliveryInputVendorType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SmsDeliveryInput")



@_attrs_define
class SmsDeliveryInput:
    """ Where a mobile number's inbound SMS are delivered. A field you leave out keeps what is stored. `method: null` turns
    forwarding off. Messages are still received and stored.

        Attributes:
            method (None | SmsDeliveryInputMethodType1 | SmsDeliveryInputMethodType2Type1 | SmsDeliveryInputMethodType3Type1
                | Unset): How messages are forwarded. Null turns forwarding off.
            vendor (None | SmsDeliveryInputVendorType1 | SmsDeliveryInputVendorType2Type1 | SmsDeliveryInputVendorType3Type1
                | Unset): The webhook payload shape. It is `generic` when you leave it out.
            destination (None | str | Unset): The webhook URL, which must be a public HTTPS address, or the email address.
                Example: https://pbx.example.com/sms.
            secret (None | str | Unset): The signing secret. Required for `yeastar` while none is stored. For `generic` and
                `3cx`, we generate one when you leave it out. A blank `secret` keeps the stored one.
     """

    method: None | SmsDeliveryInputMethodType1 | SmsDeliveryInputMethodType2Type1 | SmsDeliveryInputMethodType3Type1 | Unset = UNSET
    vendor: None | SmsDeliveryInputVendorType1 | SmsDeliveryInputVendorType2Type1 | SmsDeliveryInputVendorType3Type1 | Unset = UNSET
    destination: None | str | Unset = UNSET
    secret: None | str | Unset = UNSET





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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_method(data: object) -> None | SmsDeliveryInputMethodType1 | SmsDeliveryInputMethodType2Type1 | SmsDeliveryInputMethodType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_1 = check_sms_delivery_input_method_type_1(data)



                return method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_2_type_1 = check_sms_delivery_input_method_type_2_type_1(data)



                return method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_3_type_1 = check_sms_delivery_input_method_type_3_type_1(data)



                return method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDeliveryInputMethodType1 | SmsDeliveryInputMethodType2Type1 | SmsDeliveryInputMethodType3Type1 | Unset, data)

        method = _parse_method(d.pop("method", UNSET))


        def _parse_vendor(data: object) -> None | SmsDeliveryInputVendorType1 | SmsDeliveryInputVendorType2Type1 | SmsDeliveryInputVendorType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_1 = check_sms_delivery_input_vendor_type_1(data)



                return vendor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_2_type_1 = check_sms_delivery_input_vendor_type_2_type_1(data)



                return vendor_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_3_type_1 = check_sms_delivery_input_vendor_type_3_type_1(data)



                return vendor_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsDeliveryInputVendorType1 | SmsDeliveryInputVendorType2Type1 | SmsDeliveryInputVendorType3Type1 | Unset, data)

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


        sms_delivery_input = cls(
            method=method,
            vendor=vendor,
            destination=destination,
            secret=secret,
        )

        return sms_delivery_input

