from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_currency import check_end_user_currency
from ..models.end_user_currency import EndUserCurrency
from ..models.end_user_invoice_delivery import check_end_user_invoice_delivery
from ..models.end_user_invoice_delivery import EndUserInvoiceDelivery
from ..models.end_user_invoice_format_type_1 import check_end_user_invoice_format_type_1
from ..models.end_user_invoice_format_type_1 import EndUserInvoiceFormatType1
from ..models.end_user_invoice_format_type_2_type_1 import check_end_user_invoice_format_type_2_type_1
from ..models.end_user_invoice_format_type_2_type_1 import EndUserInvoiceFormatType2Type1
from ..models.end_user_invoice_format_type_3_type_1 import check_end_user_invoice_format_type_3_type_1
from ..models.end_user_invoice_format_type_3_type_1 import EndUserInvoiceFormatType3Type1
from ..models.end_user_status import check_end_user_status
from ..models.end_user_status import EndUserStatus
from ..models.end_user_type import check_end_user_type
from ..models.end_user_type import EndUserType
from ..models.end_user_usage_notification_method import check_end_user_usage_notification_method
from ..models.end_user_usage_notification_method import EndUserUsageNotificationMethod
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress
  from ..models.get_end_user_response_200_result_final_invoice_reasons_item import GetEndUserResponse200ResultFinalInvoiceReasonsItem





T = TypeVar("T", bound="GetEndUserResponse200Result")



@_attrs_define
class GetEndUserResponse200Result:
    """ 
        Attributes:
            end_user (str): The end user's number. Every end-user call names the end user by it. Example: 820412.
            type_ (EndUserType):
            name (str): The person's name, or the contact name for a business. Example: Jane Citizen.
            status (EndUserStatus): `suspended` means its voice services are cut off. A 000 call still goes
                through. `archived` means a former end user, put away. You can restore
                it.
            contacts_masked (bool): True while a family violence safety record withholds the contacts and addresses below.
            invoice_delivery (EndUserInvoiceDelivery):
            usage_notification_method (EndUserUsageNotificationMethod): How the end user is told about their data usage.
            currency (EndUserCurrency):
            final_invoice_allowed (bool): Whether the final invoice can be issued now.
            final_invoice_earliest_date (datetime.date | None): The earliest it can be issued, when that is known.
            final_invoice_reasons (list[GetEndUserResponse200ResultFinalInvoiceReasonsItem]): What is still open, each with
                a stable `code`. Empty when allowed, except for one `already_billed_through_end` when the last invoice already
                billed everything, so issuing makes no new invoice.
            business_name (None | str | Unset): The legal business name. Set for a business end user only.
            trading_name (None | str | Unset):
            abn (None | str | Unset): The ABN, as 11 digits. Example: 51824753556.
            acn (None | str | Unset):
            external_ref (None | str | Unset): Your own reference for the end user, such as its id in your CRM. No two of
                your end users hold the same one, so `GET /end-users?externalRef=` finds at most one. Example: CRM-10442.
            suspend_reason (None | str | Unset): The reason given when it was suspended. Null unless `status` is
                `suspended`.
            last_verified_at (datetime.datetime | None | Unset): When a one-time code we sent to the end user last proved
                who was on the call. You send the code with `POST /end-users/{endUser}/verification-codes`. Nothing requires it.
            email (None | str | Unset):
            phone (None | str | Unset):
            alt_contact_name (None | str | Unset): Another person to contact.
            alt_contact_phone (None | str | Unset):
            billing_email (None | str | Unset): Where bills go, when not to `email`.
            service_address (EndUserAddress | None | Unset):
            billing_same_as_service (bool | None | Unset): True when bills go to the service address. Null while the
                contacts are masked.
            billing_address (EndUserAddress | None | Unset): The billing address. Null when it is the service address.
            payment_terms_days (int | None | Unset): Days to pay their bills. Null uses your default.
            invoice_format (EndUserInvoiceFormatType1 | EndUserInvoiceFormatType2Type1 | EndUserInvoiceFormatType3Type1 |
                None | Unset): Summary or detailed bills. Null uses your default.
            timezone (None | str | Unset): The end user's own time zone. Their bills are cut on it, and their
                portal shows times in it. Null is your zone. Change it with
                `PATCH /end-users/{endUser}`. A change applies from their next billing
                period.
                 Example: Australia/Perth.
            credit_limit (None | str | Unset): A credit limit for your own records, in dollars including GST. Nothing
                reads it. It stops no call and no service. Null is none.
                 Example: 500.00.
            spend_limit (None | str | Unset): A monthly spend limit, in dollars including GST. The end user is
                emailed when the month's bill reaches 50, 85 and 100 per cent of it.
                Nothing is stopped. Null is none.
                 Example: 150.00.
            notes (None | str | Unset): The free-text notes on the end user's details. Your notes history is `/end-
                users/{endUser}/notes`.
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    end_user: str
    type_: EndUserType
    name: str
    status: EndUserStatus
    contacts_masked: bool
    invoice_delivery: EndUserInvoiceDelivery
    usage_notification_method: EndUserUsageNotificationMethod
    currency: EndUserCurrency
    final_invoice_allowed: bool
    final_invoice_earliest_date: datetime.date | None
    final_invoice_reasons: list[GetEndUserResponse200ResultFinalInvoiceReasonsItem]
    business_name: None | str | Unset = UNSET
    trading_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    acn: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    suspend_reason: None | str | Unset = UNSET
    last_verified_at: datetime.datetime | None | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    alt_contact_name: None | str | Unset = UNSET
    alt_contact_phone: None | str | Unset = UNSET
    billing_email: None | str | Unset = UNSET
    service_address: EndUserAddress | None | Unset = UNSET
    billing_same_as_service: bool | None | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    payment_terms_days: int | None | Unset = UNSET
    invoice_format: EndUserInvoiceFormatType1 | EndUserInvoiceFormatType2Type1 | EndUserInvoiceFormatType3Type1 | None | Unset = UNSET
    timezone: None | str | Unset = UNSET
    credit_limit: None | str | Unset = UNSET
    spend_limit: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        from ..models.get_end_user_response_200_result_final_invoice_reasons_item import GetEndUserResponse200ResultFinalInvoiceReasonsItem # noqa: PLC0415
        end_user = self.end_user

        type_: str = self.type_

        name = self.name

        status: str = self.status

        contacts_masked = self.contacts_masked

        invoice_delivery: str = self.invoice_delivery

        usage_notification_method: str = self.usage_notification_method

        currency: str = self.currency

        final_invoice_allowed = self.final_invoice_allowed

        final_invoice_earliest_date: None | str
        if isinstance(self.final_invoice_earliest_date, datetime.date):
            final_invoice_earliest_date = self.final_invoice_earliest_date.isoformat()
        else:
            final_invoice_earliest_date = self.final_invoice_earliest_date

        final_invoice_reasons = []
        for final_invoice_reasons_item_data in self.final_invoice_reasons:
            final_invoice_reasons_item = final_invoice_reasons_item_data.to_dict()
            final_invoice_reasons.append(final_invoice_reasons_item)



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

        suspend_reason: None | str | Unset
        if isinstance(self.suspend_reason, Unset):
            suspend_reason = UNSET
        else:
            suspend_reason = self.suspend_reason

        last_verified_at: None | str | Unset
        if isinstance(self.last_verified_at, Unset):
            last_verified_at = UNSET
        elif isinstance(self.last_verified_at, datetime.datetime):
            last_verified_at = self.last_verified_at.isoformat()
        else:
            last_verified_at = self.last_verified_at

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

        service_address: dict[str, Any] | None | Unset
        if isinstance(self.service_address, Unset):
            service_address = UNSET
        elif isinstance(self.service_address, EndUserAddress):
            service_address = self.service_address.to_dict()
        else:
            service_address = self.service_address

        billing_same_as_service: bool | None | Unset
        if isinstance(self.billing_same_as_service, Unset):
            billing_same_as_service = UNSET
        else:
            billing_same_as_service = self.billing_same_as_service

        billing_address: dict[str, Any] | None | Unset
        if isinstance(self.billing_address, Unset):
            billing_address = UNSET
        elif isinstance(self.billing_address, EndUserAddress):
            billing_address = self.billing_address.to_dict()
        else:
            billing_address = self.billing_address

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

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        credit_limit: None | str | Unset
        if isinstance(self.credit_limit, Unset):
            credit_limit = UNSET
        else:
            credit_limit = self.credit_limit

        spend_limit: None | str | Unset
        if isinstance(self.spend_limit, Unset):
            spend_limit = UNSET
        else:
            spend_limit = self.spend_limit

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "type": type_,
            "name": name,
            "status": status,
            "contactsMasked": contacts_masked,
            "invoiceDelivery": invoice_delivery,
            "usageNotificationMethod": usage_notification_method,
            "currency": currency,
            "finalInvoiceAllowed": final_invoice_allowed,
            "finalInvoiceEarliestDate": final_invoice_earliest_date,
            "finalInvoiceReasons": final_invoice_reasons,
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
        if suspend_reason is not UNSET:
            field_dict["suspendReason"] = suspend_reason
        if last_verified_at is not UNSET:
            field_dict["lastVerifiedAt"] = last_verified_at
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
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_same_as_service is not UNSET:
            field_dict["billingSameAsService"] = billing_same_as_service
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if payment_terms_days is not UNSET:
            field_dict["paymentTermsDays"] = payment_terms_days
        if invoice_format is not UNSET:
            field_dict["invoiceFormat"] = invoice_format
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if credit_limit is not UNSET:
            field_dict["creditLimit"] = credit_limit
        if spend_limit is not UNSET:
            field_dict["spendLimit"] = spend_limit
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        from ..models.get_end_user_response_200_result_final_invoice_reasons_item import GetEndUserResponse200ResultFinalInvoiceReasonsItem # noqa: PLC0415
        d = dict(src_dict)
        end_user = d.pop("endUser")

        type_ = check_end_user_type(d.pop("type"))




        name = d.pop("name")

        status = check_end_user_status(d.pop("status"))




        contacts_masked = d.pop("contactsMasked")

        invoice_delivery = check_end_user_invoice_delivery(d.pop("invoiceDelivery"))




        usage_notification_method = check_end_user_usage_notification_method(d.pop("usageNotificationMethod"))




        currency = check_end_user_currency(d.pop("currency"))




        final_invoice_allowed = d.pop("finalInvoiceAllowed")

        def _parse_final_invoice_earliest_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                final_invoice_earliest_date_type_0 = datetime.date.fromisoformat(data)



                return final_invoice_earliest_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        final_invoice_earliest_date = _parse_final_invoice_earliest_date(d.pop("finalInvoiceEarliestDate"))


        final_invoice_reasons = []
        _final_invoice_reasons = d.pop("finalInvoiceReasons")
        for final_invoice_reasons_item_data in (_final_invoice_reasons):
            final_invoice_reasons_item = GetEndUserResponse200ResultFinalInvoiceReasonsItem.from_dict(final_invoice_reasons_item_data)



            final_invoice_reasons.append(final_invoice_reasons_item)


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


        def _parse_suspend_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suspend_reason = _parse_suspend_reason(d.pop("suspendReason", UNSET))


        def _parse_last_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_verified_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_verified_at = _parse_last_verified_at(d.pop("lastVerifiedAt", UNSET))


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


        def _parse_billing_same_as_service(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        billing_same_as_service = _parse_billing_same_as_service(d.pop("billingSameAsService", UNSET))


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


        def _parse_payment_terms_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payment_terms_days = _parse_payment_terms_days(d.pop("paymentTermsDays", UNSET))


        def _parse_invoice_format(data: object) -> EndUserInvoiceFormatType1 | EndUserInvoiceFormatType2Type1 | EndUserInvoiceFormatType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_1 = check_end_user_invoice_format_type_1(data)



                return invoice_format_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_2_type_1 = check_end_user_invoice_format_type_2_type_1(data)



                return invoice_format_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_format_type_3_type_1 = check_end_user_invoice_format_type_3_type_1(data)



                return invoice_format_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserInvoiceFormatType1 | EndUserInvoiceFormatType2Type1 | EndUserInvoiceFormatType3Type1 | None | Unset, data)

        invoice_format = _parse_invoice_format(d.pop("invoiceFormat", UNSET))


        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))


        def _parse_credit_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_limit = _parse_credit_limit(d.pop("creditLimit", UNSET))


        def _parse_spend_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        spend_limit = _parse_spend_limit(d.pop("spendLimit", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        get_end_user_response_200_result = cls(
            end_user=end_user,
            type_=type_,
            name=name,
            status=status,
            contacts_masked=contacts_masked,
            invoice_delivery=invoice_delivery,
            usage_notification_method=usage_notification_method,
            currency=currency,
            final_invoice_allowed=final_invoice_allowed,
            final_invoice_earliest_date=final_invoice_earliest_date,
            final_invoice_reasons=final_invoice_reasons,
            business_name=business_name,
            trading_name=trading_name,
            abn=abn,
            acn=acn,
            external_ref=external_ref,
            suspend_reason=suspend_reason,
            last_verified_at=last_verified_at,
            email=email,
            phone=phone,
            alt_contact_name=alt_contact_name,
            alt_contact_phone=alt_contact_phone,
            billing_email=billing_email,
            service_address=service_address,
            billing_same_as_service=billing_same_as_service,
            billing_address=billing_address,
            payment_terms_days=payment_terms_days,
            invoice_format=invoice_format,
            timezone=timezone,
            credit_limit=credit_limit,
            spend_limit=spend_limit,
            notes=notes,
            created_at=created_at,
            updated_at=updated_at,
        )


        get_end_user_response_200_result.additional_properties = d
        return get_end_user_response_200_result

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
