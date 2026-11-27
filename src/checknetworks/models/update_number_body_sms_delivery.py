from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_number_body_sms_delivery_method_type_1 import check_update_number_body_sms_delivery_method_type_1
from ..models.update_number_body_sms_delivery_method_type_1 import UpdateNumberBodySmsDeliveryMethodType1
from ..models.update_number_body_sms_delivery_method_type_2_type_1 import check_update_number_body_sms_delivery_method_type_2_type_1
from ..models.update_number_body_sms_delivery_method_type_2_type_1 import UpdateNumberBodySmsDeliveryMethodType2Type1
from ..models.update_number_body_sms_delivery_method_type_3_type_1 import check_update_number_body_sms_delivery_method_type_3_type_1
from ..models.update_number_body_sms_delivery_method_type_3_type_1 import UpdateNumberBodySmsDeliveryMethodType3Type1
from ..models.update_number_body_sms_delivery_vendor_type_1 import check_update_number_body_sms_delivery_vendor_type_1
from ..models.update_number_body_sms_delivery_vendor_type_1 import UpdateNumberBodySmsDeliveryVendorType1
from ..models.update_number_body_sms_delivery_vendor_type_2_type_1 import check_update_number_body_sms_delivery_vendor_type_2_type_1
from ..models.update_number_body_sms_delivery_vendor_type_2_type_1 import UpdateNumberBodySmsDeliveryVendorType2Type1
from ..models.update_number_body_sms_delivery_vendor_type_3_type_1 import check_update_number_body_sms_delivery_vendor_type_3_type_1
from ..models.update_number_body_sms_delivery_vendor_type_3_type_1 import UpdateNumberBodySmsDeliveryVendorType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateNumberBodySmsDelivery")



@_attrs_define
class UpdateNumberBodySmsDelivery:
    """ Where this mobile number's inbound SMS are delivered (see above).

        Attributes:
            method (None | Unset | UpdateNumberBodySmsDeliveryMethodType1 | UpdateNumberBodySmsDeliveryMethodType2Type1 |
                UpdateNumberBodySmsDeliveryMethodType3Type1):
            vendor (None | Unset | UpdateNumberBodySmsDeliveryVendorType1 | UpdateNumberBodySmsDeliveryVendorType2Type1 |
                UpdateNumberBodySmsDeliveryVendorType3Type1): The webhook payload shape. It is `generic` when you leave it out.
            destination (None | str | Unset): The webhook URL or email address.
            secret (None | str | Unset): The signing secret. Required for `yeastar` while none is stored. For `generic` and
                `3cx`, we generate one when you leave it out.
     """

    method: None | Unset | UpdateNumberBodySmsDeliveryMethodType1 | UpdateNumberBodySmsDeliveryMethodType2Type1 | UpdateNumberBodySmsDeliveryMethodType3Type1 = UNSET
    vendor: None | Unset | UpdateNumberBodySmsDeliveryVendorType1 | UpdateNumberBodySmsDeliveryVendorType2Type1 | UpdateNumberBodySmsDeliveryVendorType3Type1 = UNSET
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
        def _parse_method(data: object) -> None | Unset | UpdateNumberBodySmsDeliveryMethodType1 | UpdateNumberBodySmsDeliveryMethodType2Type1 | UpdateNumberBodySmsDeliveryMethodType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_1 = check_update_number_body_sms_delivery_method_type_1(data)



                return method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_2_type_1 = check_update_number_body_sms_delivery_method_type_2_type_1(data)



                return method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                method_type_3_type_1 = check_update_number_body_sms_delivery_method_type_3_type_1(data)



                return method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateNumberBodySmsDeliveryMethodType1 | UpdateNumberBodySmsDeliveryMethodType2Type1 | UpdateNumberBodySmsDeliveryMethodType3Type1, data)

        method = _parse_method(d.pop("method", UNSET))


        def _parse_vendor(data: object) -> None | Unset | UpdateNumberBodySmsDeliveryVendorType1 | UpdateNumberBodySmsDeliveryVendorType2Type1 | UpdateNumberBodySmsDeliveryVendorType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_1 = check_update_number_body_sms_delivery_vendor_type_1(data)



                return vendor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_2_type_1 = check_update_number_body_sms_delivery_vendor_type_2_type_1(data)



                return vendor_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                vendor_type_3_type_1 = check_update_number_body_sms_delivery_vendor_type_3_type_1(data)



                return vendor_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateNumberBodySmsDeliveryVendorType1 | UpdateNumberBodySmsDeliveryVendorType2Type1 | UpdateNumberBodySmsDeliveryVendorType3Type1, data)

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


        update_number_body_sms_delivery = cls(
            method=method,
            vendor=vendor,
            destination=destination,
            secret=secret,
        )

        return update_number_body_sms_delivery

