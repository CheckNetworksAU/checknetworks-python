from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_body_type import check_create_end_user_body_type
from ..models.create_end_user_body_type import CreateEndUserBodyType
from ..models.end_user_details_invoice_delivery_type_1 import check_end_user_details_invoice_delivery_type_1
from ..models.end_user_details_invoice_delivery_type_1 import EndUserDetailsInvoiceDeliveryType1
from ..models.end_user_details_invoice_delivery_type_2_type_1 import check_end_user_details_invoice_delivery_type_2_type_1
from ..models.end_user_details_invoice_delivery_type_2_type_1 import EndUserDetailsInvoiceDeliveryType2Type1
from ..models.end_user_details_invoice_delivery_type_3_type_1 import check_end_user_details_invoice_delivery_type_3_type_1
from ..models.end_user_details_invoice_delivery_type_3_type_1 import EndUserDetailsInvoiceDeliveryType3Type1
from ..models.end_user_details_invoice_format_type_1 import check_end_user_details_invoice_format_type_1
from ..models.end_user_details_invoice_format_type_1 import EndUserDetailsInvoiceFormatType1
from ..models.end_user_details_invoice_format_type_2_type_1 import check_end_user_details_invoice_format_type_2_type_1
from ..models.end_user_details_invoice_format_type_2_type_1 import EndUserDetailsInvoiceFormatType2Type1
from ..models.end_user_details_invoice_format_type_3_type_1 import check_end_user_details_invoice_format_type_3_type_1
from ..models.end_user_details_invoice_format_type_3_type_1 import EndUserDetailsInvoiceFormatType3Type1
from ..models.end_user_details_usage_notification_method_type_1 import check_end_user_details_usage_notification_method_type_1
from ..models.end_user_details_usage_notification_method_type_1 import EndUserDetailsUsageNotificationMethodType1
from ..models.end_user_details_usage_notification_method_type_2_type_1 import check_end_user_details_usage_notification_method_type_2_type_1
from ..models.end_user_details_usage_notification_method_type_2_type_1 import EndUserDetailsUsageNotificationMethodType2Type1
from ..models.end_user_details_usage_notification_method_type_3_type_1 import check_end_user_details_usage_notification_method_type_3_type_1
from ..models.end_user_details_usage_notification_method_type_3_type_1 import EndUserDetailsUsageNotificationMethodType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="CreateEndUserBody")



@_attrs_define
class CreateEndUserBody:
    """ 
        Attributes:
            name (str):  Example: Jane Citizen.
            type_ (CreateEndUserBodyType):
            business_name (None | str | Unset): The legal business name. Required for a business end user. Ignored for a
                residential one.
            trading_name (None | str | Unset): Kept for a business end user only.
            abn (None | str | Unset): An ABN, checked with the ATO check digit. Spaces are allowed. Kept for a business end
                user only. Example: 51 824 753 556.
            acn (None | str | Unset): Kept for a business end user only.
            external_ref (None | str | Unset): Your own reference for the end user, such as its id in your CRM. It is unique
                on your account: one another of your end users holds, archived or not, is a 422. Matched exactly. Null or an
                empty string clears it.
            email (None | str | Unset):
            phone (None | str | Unset):
            alt_contact_name (None | str | Unset):
            alt_contact_phone (None | str | Unset):
            billing_email (None | str | Unset):
            invoice_delivery (EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 |
                EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset): How their bills are sent. On a create, left out or null
                takes your default.
            usage_notification_method (EndUserDetailsUsageNotificationMethodType1 |
                EndUserDetailsUsageNotificationMethodType2Type1 | EndUserDetailsUsageNotificationMethodType3Type1 | None |
                Unset): How they are told about their data usage. On a create, left out or null is email.
            payment_terms_days (int | None | Unset): Days to pay their bills. Null uses your default.
            invoice_format (EndUserDetailsInvoiceFormatType1 | EndUserDetailsInvoiceFormatType2Type1 |
                EndUserDetailsInvoiceFormatType3Type1 | None | Unset): Null uses your default.
            credit_limit (float | None | str | Unset): Dollars including GST, for your own records. Nothing reads it. Null
                is none. Example: 500.00.
            spend_limit (float | None | str | Unset): A monthly spend limit, in dollars including GST. The end user is
                emailed at 50, 85 and 100 per cent of it. Nothing is stopped. Null is
                none.
                 Example: 150.00.
            notes (None | str | Unset):
            service_address (EndUserAddress | None | Unset):
            billing_address (EndUserAddress | None | Unset): Left out or null, bills go to the service address.
     """

    name: str
    type_: CreateEndUserBodyType
    business_name: None | str | Unset = UNSET
    trading_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    acn: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    alt_contact_name: None | str | Unset = UNSET
    alt_contact_phone: None | str | Unset = UNSET
    billing_email: None | str | Unset = UNSET
    invoice_delivery: EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 | EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset = UNSET
    usage_notification_method: EndUserDetailsUsageNotificationMethodType1 | EndUserDetailsUsageNotificationMethodType2Type1 | EndUserDetailsUsageNotificationMethodType3Type1 | None | Unset = UNSET
    payment_terms_days: int | None | Unset = UNSET
    invoice_format: EndUserDetailsInvoiceFormatType1 | EndUserDetailsInvoiceFormatType2Type1 | EndUserDetailsInvoiceFormatType3Type1 | None | Unset = UNSET
    credit_limit: float | None | str | Unset = UNSET
    spend_limit: float | None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    service_address: EndUserAddress | None | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        name = self.name

        type_: str = self.type_

        business_name: None | str | Unset
        if isinstance(self.business_name, Unset):
            business_name = UNSET
        else:
            business_name = self.business_name

        trading_name: None | str | Unset
        if isinstance(self.trading_name, Unset):
            trading_name = UNSET
        else:
            trading_name = self.trading_name

        abn: None | str | Unset
        if isinstance(self.abn, Unset):
            abn = UNSET
        else:
            abn = self.abn

        acn: None | str | Unset
        if isinstance(self.acn, Unset):
            acn = UNSET
        else:
            acn = self.acn

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        alt_contact_name: None | str | Unset
        if isinstance(self.alt_contact_name, Unset):
            alt_contact_name = UNSET
        else:
            alt_contact_name = self.alt_contact_name

        alt_contact_phone: None | str | Unset
        if isinstance(self.alt_contact_phone, Unset):
            alt_contact_phone = UNSET
        else:
            alt_contact_phone = self.alt_contact_phone

        billing_email: None | str | Unset
        if isinstance(self.billing_email, Unset):
            billing_email = UNSET
        else:
            billing_email = self.billing_email

        invoice_delivery: None | str | Unset
        if isinstance(self.invoice_delivery, Unset):
            invoice_delivery = UNSET
        elif isinstance(self.invoice_delivery, str):
            invoice_delivery = self.invoice_delivery
        elif isinstance(self.invoice_delivery, str):
            invoice_delivery = self.invoice_delivery
        elif isinstance(self.invoice_delivery, str):
            invoice_delivery = self.invoice_delivery
        else:
            invoice_delivery = self.invoice_delivery

        usage_notification_method: None | str | Unset
        if isinstance(self.usage_notification_method, Unset):
            usage_notification_method = UNSET
        elif isinstance(self.usage_notification_method, str):
            usage_notification_method = self.usage_notification_method
        elif isinstance(self.usage_notification_method, str):
            usage_notification_method = self.usage_notification_method
        elif isinstance(self.usage_notification_method, str):
            usage_notification_method = self.usage_notification_method
        else:
            usage_notification_method = self.usage_notification_method

        payment_terms_days: int | None | Unset
        if isinstance(self.payment_terms_days, Unset):
            payment_terms_days = UNSET
        else:
            payment_terms_days = self.payment_terms_days

        invoice_format: None | str | Unset
        if isinstance(self.invoice_format, Unset):
            invoice_format = UNSET
        elif isinstance(self.invoice_format, str):
            invoice_format = self.invoice_format
        elif isinstance(self.invoice_format, str):
            invoice_format = self.invoice_format
        elif isinstance(self.invoice_format, str):
            invoice_format = self.invoice_format
        else:
            invoice_format = self.invoice_format

        credit_limit: float | None | str | Unset
        if isinstance(self.credit_limit, Unset):
            credit_limit = UNSET
        else:
            credit_limit = self.credit_limit

        spend_limit: float | None | str | Unset
        if isinstance(self.spend_limit, Unset):
            spend_limit = UNSET
        else:
            spend_limit = self.spend_limit

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        service_address: dict[str, Any] | None | Unset
        if isinstance(self.service_address, Unset):
            service_address = UNSET
        elif isinstance(self.service_address, EndUserAddress):
            service_address = self.service_address.to_dict()
        else:
            service_address = self.service_address

        billing_address: dict[str, Any] | None | Unset
        if isinstance(self.billing_address, Unset):
            billing_address = UNSET
        elif isinstance(self.billing_address, EndUserAddress):
            billing_address = self.billing_address.to_dict()
        else:
            billing_address = self.billing_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "type": type_,
        })
        if business_name is not UNSET:
            field_dict["businessName"] = business_name
        if trading_name is not UNSET:
            field_dict["tradingName"] = trading_name
        if abn is not UNSET:
            field_dict["abn"] = abn
        if acn is not UNSET:
            field_dict["acn"] = acn
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if alt_contact_name is not UNSET:
            field_dict["altContactName"] = alt_contact_name
        if alt_contact_phone is not UNSET:
            field_dict["altContactPhone"] = alt_contact_phone
        if billing_email is not UNSET:
            field_dict["billingEmail"] = billing_email
        if invoice_delivery is not UNSET:
            field_dict["invoiceDelivery"] = invoice_delivery
        if usage_notification_method is not UNSET:
            field_dict["usageNotificationMethod"] = usage_notification_method
        if payment_terms_days is not UNSET:
            field_dict["paymentTermsDays"] = payment_terms_days
        if invoice_format is not UNSET:
            field_dict["invoiceFormat"] = invoice_format
        if credit_limit is not UNSET:
            field_dict["creditLimit"] = credit_limit
        if spend_limit is not UNSET:
            field_dict["spendLimit"] = spend_limit
        if notes is not UNSET:
            field_dict["notes"] = notes
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        type_ = check_create_end_user_body_type(d.pop("type"))




        def _parse_business_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_name = _parse_business_name(d.pop("businessName", UNSET))


        def _parse_trading_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trading_name = _parse_trading_name(d.pop("tradingName", UNSET))


        def _parse_abn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abn = _parse_abn(d.pop("abn", UNSET))


        def _parse_acn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acn = _parse_acn(d.pop("acn", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_alt_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_name = _parse_alt_contact_name(d.pop("altContactName", UNSET))


        def _parse_alt_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_phone = _parse_alt_contact_phone(d.pop("altContactPhone", UNSET))


        def _parse_billing_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_email = _parse_billing_email(d.pop("billingEmail", UNSET))


        def _parse_invoice_delivery(data: object) -> EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 | EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_delivery_type_1 = check_end_user_details_invoice_delivery_type_1(data)



                return invoice_delivery_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_delivery_type_2_type_1 = check_end_user_details_invoice_delivery_type_2_type_1(data)



                return invoice_delivery_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_delivery_type_3_type_1 = check_end_user_details_invoice_delivery_type_3_type_1(data)



                return invoice_delivery_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 | EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset, data)

        invoice_delivery = _parse_invoice_delivery(d.pop("invoiceDelivery", UNSET))


        def _parse_usage_notification_method(data: object) -> EndUserDetailsUsageNotificationMethodType1 | EndUserDetailsUsageNotificationMethodType2Type1 | EndUserDetailsUsageNotificationMethodType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_notification_method_type_1 = check_end_user_details_usage_notification_method_type_1(data)



                return usage_notification_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_notification_method_type_2_type_1 = check_end_user_details_usage_notification_method_type_2_type_1(data)



                return usage_notification_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_notification_method_type_3_type_1 = check_end_user_details_usage_notification_method_type_3_type_1(data)



                return usage_notification_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsUsageNotificationMethodType1 | EndUserDetailsUsageNotificationMethodType2Type1 | EndUserDetailsUsageNotificationMethodType3Type1 | None | Unset, data)

        usage_notification_method = _parse_usage_notification_method(d.pop("usageNotificationMethod", UNSET))


        def _parse_payment_terms_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payment_terms_days = _parse_payment_terms_days(d.pop("paymentTermsDays", UNSET))


        def _parse_invoice_format(data: object) -> EndUserDetailsInvoiceFormatType1 | EndUserDetailsInvoiceFormatType2Type1 | EndUserDetailsInvoiceFormatType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_1 = check_end_user_details_invoice_format_type_1(data)



                return invoice_format_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_2_type_1 = check_end_user_details_invoice_format_type_2_type_1(data)



                return invoice_format_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_3_type_1 = check_end_user_details_invoice_format_type_3_type_1(data)



                return invoice_format_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsInvoiceFormatType1 | EndUserDetailsInvoiceFormatType2Type1 | EndUserDetailsInvoiceFormatType3Type1 | None | Unset, data)

        invoice_format = _parse_invoice_format(d.pop("invoiceFormat", UNSET))


        def _parse_credit_limit(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        credit_limit = _parse_credit_limit(d.pop("creditLimit", UNSET))


        def _parse_spend_limit(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        spend_limit = _parse_spend_limit(d.pop("spendLimit", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_service_address(data: object) -> EndUserAddress | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_address_type_0 = EndUserAddress.from_dict(data)



                return service_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAddress | None | Unset, data)

        service_address = _parse_service_address(d.pop("serviceAddress", UNSET))


        def _parse_billing_address(data: object) -> EndUserAddress | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billing_address_type_0 = EndUserAddress.from_dict(data)



                return billing_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAddress | None | Unset, data)

        billing_address = _parse_billing_address(d.pop("billingAddress", UNSET))


        create_end_user_body = cls(
            name=name,
            type_=type_,
            business_name=business_name,
            trading_name=trading_name,
            abn=abn,
            acn=acn,
            external_ref=external_ref,
            email=email,
            phone=phone,
            alt_contact_name=alt_contact_name,
            alt_contact_phone=alt_contact_phone,
            billing_email=billing_email,
            invoice_delivery=invoice_delivery,
            usage_notification_method=usage_notification_method,
            payment_terms_days=payment_terms_days,
            invoice_format=invoice_format,
            credit_limit=credit_limit,
            spend_limit=spend_limit,
            notes=notes,
            service_address=service_address,
            billing_address=billing_address,
        )


        create_end_user_body.additional_properties = d
        return create_end_user_body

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
