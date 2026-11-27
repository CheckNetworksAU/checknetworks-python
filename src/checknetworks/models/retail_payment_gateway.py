from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_payment_gateway_enabled_methods_item import check_retail_payment_gateway_enabled_methods_item
from ..models.retail_payment_gateway_enabled_methods_item import RetailPaymentGatewayEnabledMethodsItem
from ..models.retail_payment_gateway_gateway import check_retail_payment_gateway_gateway
from ..models.retail_payment_gateway_gateway import RetailPaymentGatewayGateway
from ..models.retail_payment_gateway_status_type_1 import check_retail_payment_gateway_status_type_1
from ..models.retail_payment_gateway_status_type_1 import RetailPaymentGatewayStatusType1
from ..models.retail_payment_gateway_status_type_2_type_1 import check_retail_payment_gateway_status_type_2_type_1
from ..models.retail_payment_gateway_status_type_2_type_1 import RetailPaymentGatewayStatusType2Type1
from ..models.retail_payment_gateway_status_type_3_type_1 import check_retail_payment_gateway_status_type_3_type_1
from ..models.retail_payment_gateway_status_type_3_type_1 import RetailPaymentGatewayStatusType3Type1
from ..models.retail_payment_gateway_supported_methods_item import check_retail_payment_gateway_supported_methods_item
from ..models.retail_payment_gateway_supported_methods_item import RetailPaymentGatewaySupportedMethodsItem
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RetailPaymentGateway")



@_attrs_define
class RetailPaymentGateway:
    """ One payment gateway you take your end users' card or direct debit payments through. No key, webhook secret or
    callback address is ever returned.

        Attributes:
            gateway (RetailPaymentGatewayGateway | Unset):  Example: stripe.
            name (str | Unset):  Example: Stripe.
            connected (bool | Unset): Whether keys for this gateway are saved. Example: True.
            status (None | RetailPaymentGatewayStatusType1 | RetailPaymentGatewayStatusType2Type1 |
                RetailPaymentGatewayStatusType3Type1 | Unset): `verified` means the keys passed our check when they were last
                saved or the gateway was switched back on. `unverified` means they did not, so end users are not offered the
                gateway. `disabled` means you switched it off, and we keep its keys. Null when not connected. Example: verified.
            working (bool | Unset): Whether end users are offered this gateway now (its status is verified). Example: True.
            supported_methods (list[RetailPaymentGatewaySupportedMethodsItem] | Unset): The payment methods this gateway can
                take. Example: ['card'].
            enabled_methods (list[RetailPaymentGatewayEnabledMethodsItem] | Unset): The payment methods you have turned it
                on for. Empty when not connected. Example: ['card'].
            verified_at (datetime.datetime | None | Unset): When the keys last passed our check. Null when they never have,
                or after a failed check. Example: 2026-11-20T03:15:00+00:00.
            last_checked_at (datetime.datetime | None | Unset): When we last checked the keys, whether or not they passed.
                The keys are checked when they are saved or the gateway is switched back on. Null when no check has been
                recorded. Example: 2026-11-20T03:15:00+00:00.
            last_error (None | str | Unset): Why the last check failed, as the portal shows it. It is the gateway's own
                reason and its HTTP status, or why it could not be reached. Null when the check passed or none has run. It never
                contains key material.
     """

    gateway: RetailPaymentGatewayGateway | Unset = UNSET
    name: str | Unset = UNSET
    connected: bool | Unset = UNSET
    status: None | RetailPaymentGatewayStatusType1 | RetailPaymentGatewayStatusType2Type1 | RetailPaymentGatewayStatusType3Type1 | Unset = UNSET
    working: bool | Unset = UNSET
    supported_methods: list[RetailPaymentGatewaySupportedMethodsItem] | Unset = UNSET
    enabled_methods: list[RetailPaymentGatewayEnabledMethodsItem] | Unset = UNSET
    verified_at: datetime.datetime | None | Unset = UNSET
    last_checked_at: datetime.datetime | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        gateway: str | Unset = UNSET
        if not isinstance(self.gateway, Unset):
            gateway = self.gateway


        name = self.name

        connected = self.connected

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        else:
            status = self.status

        working = self.working

        supported_methods: list[str] | Unset = UNSET
        if not isinstance(self.supported_methods, Unset):
            supported_methods = []
            for supported_methods_item_data in self.supported_methods:
                supported_methods_item: str = supported_methods_item_data
                supported_methods.append(supported_methods_item)



        enabled_methods: list[str] | Unset = UNSET
        if not isinstance(self.enabled_methods, Unset):
            enabled_methods = []
            for enabled_methods_item_data in self.enabled_methods:
                enabled_methods_item: str = enabled_methods_item_data
                enabled_methods.append(enabled_methods_item)



        verified_at: None | str | Unset
        if isinstance(self.verified_at, Unset):
            verified_at = UNSET
        elif isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        last_checked_at: None | str | Unset
        if isinstance(self.last_checked_at, Unset):
            last_checked_at = UNSET
        elif isinstance(self.last_checked_at, datetime.datetime):
            last_checked_at = self.last_checked_at.isoformat()
        else:
            last_checked_at = self.last_checked_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if name is not UNSET:
            field_dict["name"] = name
        if connected is not UNSET:
            field_dict["connected"] = connected
        if status is not UNSET:
            field_dict["status"] = status
        if working is not UNSET:
            field_dict["working"] = working
        if supported_methods is not UNSET:
            field_dict["supportedMethods"] = supported_methods
        if enabled_methods is not UNSET:
            field_dict["enabledMethods"] = enabled_methods
        if verified_at is not UNSET:
            field_dict["verifiedAt"] = verified_at
        if last_checked_at is not UNSET:
            field_dict["lastCheckedAt"] = last_checked_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _gateway = d.pop("gateway", UNSET)
        gateway: RetailPaymentGatewayGateway | Unset
        if isinstance(_gateway,  Unset):
            gateway = UNSET
        else:
            gateway = check_retail_payment_gateway_gateway(_gateway)




        name = d.pop("name", UNSET)

        connected = d.pop("connected", UNSET)

        def _parse_status(data: object) -> None | RetailPaymentGatewayStatusType1 | RetailPaymentGatewayStatusType2Type1 | RetailPaymentGatewayStatusType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = check_retail_payment_gateway_status_type_1(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = check_retail_payment_gateway_status_type_2_type_1(data)



                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = check_retail_payment_gateway_status_type_3_type_1(data)



                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RetailPaymentGatewayStatusType1 | RetailPaymentGatewayStatusType2Type1 | RetailPaymentGatewayStatusType3Type1 | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        working = d.pop("working", UNSET)

        _supported_methods = d.pop("supportedMethods", UNSET)
        supported_methods: list[RetailPaymentGatewaySupportedMethodsItem] | Unset = UNSET
        if _supported_methods is not UNSET:
            supported_methods = []
            for supported_methods_item_data in _supported_methods:
                supported_methods_item = check_retail_payment_gateway_supported_methods_item(supported_methods_item_data)



                supported_methods.append(supported_methods_item)


        _enabled_methods = d.pop("enabledMethods", UNSET)
        enabled_methods: list[RetailPaymentGatewayEnabledMethodsItem] | Unset = UNSET
        if _enabled_methods is not UNSET:
            enabled_methods = []
            for enabled_methods_item_data in _enabled_methods:
                enabled_methods_item = check_retail_payment_gateway_enabled_methods_item(enabled_methods_item_data)



                enabled_methods.append(enabled_methods_item)


        def _parse_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)



                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt", UNSET))


        def _parse_last_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_checked_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_checked_at = _parse_last_checked_at(d.pop("lastCheckedAt", UNSET))


        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        retail_payment_gateway = cls(
            gateway=gateway,
            name=name,
            connected=connected,
            status=status,
            working=working,
            supported_methods=supported_methods,
            enabled_methods=enabled_methods,
            verified_at=verified_at,
            last_checked_at=last_checked_at,
            last_error=last_error,
        )


        retail_payment_gateway.additional_properties = d
        return retail_payment_gateway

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
