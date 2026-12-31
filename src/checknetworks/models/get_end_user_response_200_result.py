from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_alt_contact_salutation_type_1 import check_end_user_alt_contact_salutation_type_1
from ..models.end_user_alt_contact_salutation_type_1 import EndUserAltContactSalutationType1
from ..models.end_user_alt_contact_salutation_type_2_type_1 import check_end_user_alt_contact_salutation_type_2_type_1
from ..models.end_user_alt_contact_salutation_type_2_type_1 import EndUserAltContactSalutationType2Type1
from ..models.end_user_alt_contact_salutation_type_3_type_1 import check_end_user_alt_contact_salutation_type_3_type_1
from ..models.end_user_alt_contact_salutation_type_3_type_1 import EndUserAltContactSalutationType3Type1
from ..models.end_user_billing_contact_salutation_type_1 import check_end_user_billing_contact_salutation_type_1
from ..models.end_user_billing_contact_salutation_type_1 import EndUserBillingContactSalutationType1
from ..models.end_user_billing_contact_salutation_type_2_type_1 import check_end_user_billing_contact_salutation_type_2_type_1
from ..models.end_user_billing_contact_salutation_type_2_type_1 import EndUserBillingContactSalutationType2Type1
from ..models.end_user_billing_contact_salutation_type_3_type_1 import check_end_user_billing_contact_salutation_type_3_type_1
from ..models.end_user_billing_contact_salutation_type_3_type_1 import EndUserBillingContactSalutationType3Type1
from ..models.end_user_currency import check_end_user_currency
from ..models.end_user_currency import EndUserCurrency
from ..models.end_user_entity_type_type_1 import check_end_user_entity_type_type_1
from ..models.end_user_entity_type_type_1 import EndUserEntityTypeType1
from ..models.end_user_entity_type_type_2_type_1 import check_end_user_entity_type_type_2_type_1
from ..models.end_user_entity_type_type_2_type_1 import EndUserEntityTypeType2Type1
from ..models.end_user_entity_type_type_3_type_1 import check_end_user_entity_type_type_3_type_1
from ..models.end_user_entity_type_type_3_type_1 import EndUserEntityTypeType3Type1
from ..models.end_user_invoice_delivery import check_end_user_invoice_delivery
from ..models.end_user_invoice_delivery import EndUserInvoiceDelivery
from ..models.end_user_invoice_format_type_1 import check_end_user_invoice_format_type_1
from ..models.end_user_invoice_format_type_1 import EndUserInvoiceFormatType1
from ..models.end_user_invoice_format_type_2_type_1 import check_end_user_invoice_format_type_2_type_1
from ..models.end_user_invoice_format_type_2_type_1 import EndUserInvoiceFormatType2Type1
from ..models.end_user_invoice_format_type_3_type_1 import check_end_user_invoice_format_type_3_type_1
from ..models.end_user_invoice_format_type_3_type_1 import EndUserInvoiceFormatType3Type1
from ..models.end_user_no_delivery_reason_type_1 import check_end_user_no_delivery_reason_type_1
from ..models.end_user_no_delivery_reason_type_1 import EndUserNoDeliveryReasonType1
from ..models.end_user_no_delivery_reason_type_2_type_1 import check_end_user_no_delivery_reason_type_2_type_1
from ..models.end_user_no_delivery_reason_type_2_type_1 import EndUserNoDeliveryReasonType2Type1
from ..models.end_user_no_delivery_reason_type_3_type_1 import check_end_user_no_delivery_reason_type_3_type_1
from ..models.end_user_no_delivery_reason_type_3_type_1 import EndUserNoDeliveryReasonType3Type1
from ..models.end_user_salutation_type_1 import check_end_user_salutation_type_1
from ..models.end_user_salutation_type_1 import EndUserSalutationType1
from ..models.end_user_salutation_type_2_type_1 import check_end_user_salutation_type_2_type_1
from ..models.end_user_salutation_type_2_type_1 import EndUserSalutationType2Type1
from ..models.end_user_salutation_type_3_type_1 import check_end_user_salutation_type_3_type_1
from ..models.end_user_salutation_type_3_type_1 import EndUserSalutationType3Type1
from ..models.end_user_status import check_end_user_status
from ..models.end_user_status import EndUserStatus
from ..models.end_user_type import check_end_user_type
from ..models.end_user_type import EndUserType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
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
            name (str): The person's full name, or the contact name for a business. When there is a `firstName`, it is made
                from `firstName` and `lastName`. Example: Jane Citizen.
            status (EndUserStatus): `suspended` means its voice services are cut off. A 000 call still goes
                through. `archived` means a former end user, put away. You can restore
                it.
            contacts_masked (bool): True while a family violence safety record withholds the contacts and addresses below.
            invoice_delivery (EndUserInvoiceDelivery): How we deliver their bills. With `none` we deliver none.
                `noDeliveryReason` says why.
            currency (EndUserCurrency):
            final_invoice_allowed (bool): Whether the final invoice can be issued now.
            final_invoice_earliest_date (datetime.date | None): The earliest it can be issued, when that is known.
            final_invoice_reasons (list[GetEndUserResponse200ResultFinalInvoiceReasonsItem]): What is still open, each with
                a stable `code`. Empty when allowed, except for one `already_billed_through_end` when the last invoice already
                billed everything, so issuing makes no new invoice.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            salutation (EndUserSalutationType1 | EndUserSalutationType2Type1 | EndUserSalutationType3Type1 | None | Unset):
            first_name (None | str | Unset): Null when only a full `name` was ever given. Example: Jane.
            last_name (None | str | Unset): Null when only a full `name` was ever given, or when that name was one word.
                Example: Citizen.
            business_name (None | str | Unset): The legal business name. Set for a business end user only.
            trading_name (None | str | Unset):
            abn (None | str | Unset): The ABN, as 11 digits. Example: 51824753556.
            acn (None | str | Unset):
            entity_type (EndUserEntityTypeType1 | EndUserEntityTypeType2Type1 | EndUserEntityTypeType3Type1 | None | Unset):
                What kind of legal entity the business is. Null when you have not said, and for a residential end user.
            external_ref (None | str | Unset): Your own reference for the end user, such as its id in your CRM. No two of
                your end users hold the same one, so `GET /end-users?externalRef=` finds at most one. Example: CRM-10442.
            suspend_reason (None | str | Unset): The reason given when it was suspended. Null unless `status` is
                `suspended`.
            last_verified_at (datetime.datetime | None | Unset): When a one-time code we sent to the end user last proved
                who was on the call. You send the code with `POST /end-users/{endUser}/verification-codes`. Nothing requires it.
            email (None | str | Unset):
            phone (None | str | Unset):
            alt_contact_name (None | str | Unset): The full name of the secondary contact, another person to contact.
            alt_contact_salutation (EndUserAltContactSalutationType1 | EndUserAltContactSalutationType2Type1 |
                EndUserAltContactSalutationType3Type1 | None | Unset):
            alt_contact_first_name (None | str | Unset):
            alt_contact_last_name (None | str | Unset):
            alt_contact_email (None | str | Unset):
            alt_contact_phone (None | str | Unset):
            billing_contact_name (None | str | Unset): The full name of the billing contact, the person their invoices and
                payment reminders go to. The billing contact's fields and `billingEmail`
                are all null when that is the end user's own contact. One stored before
                billing contacts had names may have only a `billingEmail`.
            billing_contact_salutation (EndUserBillingContactSalutationType1 | EndUserBillingContactSalutationType2Type1 |
                EndUserBillingContactSalutationType3Type1 | None | Unset):
            billing_contact_first_name (None | str | Unset):
            billing_contact_last_name (None | str | Unset):
            billing_contact_phone (None | str | Unset):
            billing_email (None | str | Unset): The billing contact's email. Bills go to `email` when it is null.
            service_address (EndUserAddress | None | Unset): An address kept on the end user. Each service has its own
                address, given when you order it, so this is often null.
            billing_same_as_service (bool | None | Unset): True when there is no billing address, so bills use the service
                address if there is one. Null while the contacts are masked.
            billing_address (EndUserAddress | None | Unset): The billing address. Null when there is none.
            no_delivery_reason (EndUserNoDeliveryReasonType1 | EndUserNoDeliveryReasonType2Type1 |
                EndUserNoDeliveryReasonType3Type1 | None | Unset): Why no bill is delivered. Null unless `invoiceDelivery` is
                `none`.
                `external` means you send the bill yourself, from your own system or
                your PSA. `no_bill` means no bill is issued: the end user pays a fixed
                monthly amount automatically and has agreed to get no bill.
            no_bill_amount (None | str | Unset): The fixed amount the end user pays each month, in dollars including
                GST. Null unless `noDeliveryReason` is `no_bill`. We email the bill for
                a month that is more than 10 per cent over it.
                 Example: 89.00.
            no_bill_agreed_on (datetime.date | None | Unset): The day the end user agreed to get no bill.
            no_bill_agreed_how (None | str | Unset): How they agreed. Example: Signed order form.
            no_bill_next_amount (None | str | Unset): The new fixed amount, when you have changed it. It applies from
                `noBillNextFrom`. Example: 95.00.
            no_bill_next_from (datetime.date | None | Unset): The first day of the billing period the new fixed amount
                starts with. It is at least 10 working days after you changed it.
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
    currency: EndUserCurrency
    final_invoice_allowed: bool
    final_invoice_earliest_date: datetime.date | None
    final_invoice_reasons: list[GetEndUserResponse200ResultFinalInvoiceReasonsItem]
    brand: None | Unset | UUID = UNSET
    salutation: EndUserSalutationType1 | EndUserSalutationType2Type1 | EndUserSalutationType3Type1 | None | Unset = UNSET
    first_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    business_name: None | str | Unset = UNSET
    trading_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    acn: None | str | Unset = UNSET
    entity_type: EndUserEntityTypeType1 | EndUserEntityTypeType2Type1 | EndUserEntityTypeType3Type1 | None | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    suspend_reason: None | str | Unset = UNSET
    last_verified_at: datetime.datetime | None | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    alt_contact_name: None | str | Unset = UNSET
    alt_contact_salutation: EndUserAltContactSalutationType1 | EndUserAltContactSalutationType2Type1 | EndUserAltContactSalutationType3Type1 | None | Unset = UNSET
    alt_contact_first_name: None | str | Unset = UNSET
    alt_contact_last_name: None | str | Unset = UNSET
    alt_contact_email: None | str | Unset = UNSET
    alt_contact_phone: None | str | Unset = UNSET
    billing_contact_name: None | str | Unset = UNSET
    billing_contact_salutation: EndUserBillingContactSalutationType1 | EndUserBillingContactSalutationType2Type1 | EndUserBillingContactSalutationType3Type1 | None | Unset = UNSET
    billing_contact_first_name: None | str | Unset = UNSET
    billing_contact_last_name: None | str | Unset = UNSET
    billing_contact_phone: None | str | Unset = UNSET
    billing_email: None | str | Unset = UNSET
    service_address: EndUserAddress | None | Unset = UNSET
    billing_same_as_service: bool | None | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    no_delivery_reason: EndUserNoDeliveryReasonType1 | EndUserNoDeliveryReasonType2Type1 | EndUserNoDeliveryReasonType3Type1 | None | Unset = UNSET
    no_bill_amount: None | str | Unset = UNSET
    no_bill_agreed_on: datetime.date | None | Unset = UNSET
    no_bill_agreed_how: None | str | Unset = UNSET
    no_bill_next_amount: None | str | Unset = UNSET
    no_bill_next_from: datetime.date | None | Unset = UNSET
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



        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        salutation: None | str | Unset
        if isinstance(self.salutation, Unset):
            salutation = UNSET
        elif isinstance(self.salutation, str):
            salutation = self.salutation
        elif isinstance(self.salutation, str):
            salutation = self.salutation
        elif isinstance(self.salutation, str):
            salutation = self.salutation
        else:
            salutation = self.salutation

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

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

        entity_type: None | str | Unset
        if isinstance(self.entity_type, Unset):
            entity_type = UNSET
        elif isinstance(self.entity_type, str):
            entity_type = self.entity_type
        elif isinstance(self.entity_type, str):
            entity_type = self.entity_type
        elif isinstance(self.entity_type, str):
            entity_type = self.entity_type
        else:
            entity_type = self.entity_type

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

        alt_contact_salutation: None | str | Unset
        if isinstance(self.alt_contact_salutation, Unset):
            alt_contact_salutation = UNSET
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        else:
            alt_contact_salutation = self.alt_contact_salutation

        alt_contact_first_name: None | str | Unset
        if isinstance(self.alt_contact_first_name, Unset):
            alt_contact_first_name = UNSET
        else:
            alt_contact_first_name = self.alt_contact_first_name

        alt_contact_last_name: None | str | Unset
        if isinstance(self.alt_contact_last_name, Unset):
            alt_contact_last_name = UNSET
        else:
            alt_contact_last_name = self.alt_contact_last_name

        alt_contact_email: None | str | Unset
        if isinstance(self.alt_contact_email, Unset):
            alt_contact_email = UNSET
        else:
            alt_contact_email = self.alt_contact_email

        alt_contact_phone: None | str | Unset
        if isinstance(self.alt_contact_phone, Unset):
            alt_contact_phone = UNSET
        else:
            alt_contact_phone = self.alt_contact_phone

        billing_contact_name: None | str | Unset
        if isinstance(self.billing_contact_name, Unset):
            billing_contact_name = UNSET
        else:
            billing_contact_name = self.billing_contact_name

        billing_contact_salutation: None | str | Unset
        if isinstance(self.billing_contact_salutation, Unset):
            billing_contact_salutation = UNSET
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        else:
            billing_contact_salutation = self.billing_contact_salutation

        billing_contact_first_name: None | str | Unset
        if isinstance(self.billing_contact_first_name, Unset):
            billing_contact_first_name = UNSET
        else:
            billing_contact_first_name = self.billing_contact_first_name

        billing_contact_last_name: None | str | Unset
        if isinstance(self.billing_contact_last_name, Unset):
            billing_contact_last_name = UNSET
        else:
            billing_contact_last_name = self.billing_contact_last_name

        billing_contact_phone: None | str | Unset
        if isinstance(self.billing_contact_phone, Unset):
            billing_contact_phone = UNSET
        else:
            billing_contact_phone = self.billing_contact_phone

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

        no_delivery_reason: None | str | Unset
        if isinstance(self.no_delivery_reason, Unset):
            no_delivery_reason = UNSET
        elif isinstance(self.no_delivery_reason, str):
            no_delivery_reason = self.no_delivery_reason
        elif isinstance(self.no_delivery_reason, str):
            no_delivery_reason = self.no_delivery_reason
        elif isinstance(self.no_delivery_reason, str):
            no_delivery_reason = self.no_delivery_reason
        else:
            no_delivery_reason = self.no_delivery_reason

        no_bill_amount: None | str | Unset
        if isinstance(self.no_bill_amount, Unset):
            no_bill_amount = UNSET
        else:
            no_bill_amount = self.no_bill_amount

        no_bill_agreed_on: None | str | Unset
        if isinstance(self.no_bill_agreed_on, Unset):
            no_bill_agreed_on = UNSET
        elif isinstance(self.no_bill_agreed_on, datetime.date):
            no_bill_agreed_on = self.no_bill_agreed_on.isoformat()
        else:
            no_bill_agreed_on = self.no_bill_agreed_on

        no_bill_agreed_how: None | str | Unset
        if isinstance(self.no_bill_agreed_how, Unset):
            no_bill_agreed_how = UNSET
        else:
            no_bill_agreed_how = self.no_bill_agreed_how

        no_bill_next_amount: None | str | Unset
        if isinstance(self.no_bill_next_amount, Unset):
            no_bill_next_amount = UNSET
        else:
            no_bill_next_amount = self.no_bill_next_amount

        no_bill_next_from: None | str | Unset
        if isinstance(self.no_bill_next_from, Unset):
            no_bill_next_from = UNSET
        elif isinstance(self.no_bill_next_from, datetime.date):
            no_bill_next_from = self.no_bill_next_from.isoformat()
        else:
            no_bill_next_from = self.no_bill_next_from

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
            "currency": currency,
            "finalInvoiceAllowed": final_invoice_allowed,
            "finalInvoiceEarliestDate": final_invoice_earliest_date,
            "finalInvoiceReasons": final_invoice_reasons,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if salutation is not UNSET:
            field_dict["salutation"] = salutation
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if business_name is not UNSET:
            field_dict["businessName"] = business_name
        if trading_name is not UNSET:
            field_dict["tradingName"] = trading_name
        if abn is not UNSET:
            field_dict["abn"] = abn
        if acn is not UNSET:
            field_dict["acn"] = acn
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type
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
        if alt_contact_salutation is not UNSET:
            field_dict["altContactSalutation"] = alt_contact_salutation
        if alt_contact_first_name is not UNSET:
            field_dict["altContactFirstName"] = alt_contact_first_name
        if alt_contact_last_name is not UNSET:
            field_dict["altContactLastName"] = alt_contact_last_name
        if alt_contact_email is not UNSET:
            field_dict["altContactEmail"] = alt_contact_email
        if alt_contact_phone is not UNSET:
            field_dict["altContactPhone"] = alt_contact_phone
        if billing_contact_name is not UNSET:
            field_dict["billingContactName"] = billing_contact_name
        if billing_contact_salutation is not UNSET:
            field_dict["billingContactSalutation"] = billing_contact_salutation
        if billing_contact_first_name is not UNSET:
            field_dict["billingContactFirstName"] = billing_contact_first_name
        if billing_contact_last_name is not UNSET:
            field_dict["billingContactLastName"] = billing_contact_last_name
        if billing_contact_phone is not UNSET:
            field_dict["billingContactPhone"] = billing_contact_phone
        if billing_email is not UNSET:
            field_dict["billingEmail"] = billing_email
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_same_as_service is not UNSET:
            field_dict["billingSameAsService"] = billing_same_as_service
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if no_delivery_reason is not UNSET:
            field_dict["noDeliveryReason"] = no_delivery_reason
        if no_bill_amount is not UNSET:
            field_dict["noBillAmount"] = no_bill_amount
        if no_bill_agreed_on is not UNSET:
            field_dict["noBillAgreedOn"] = no_bill_agreed_on
        if no_bill_agreed_how is not UNSET:
            field_dict["noBillAgreedHow"] = no_bill_agreed_how
        if no_bill_next_amount is not UNSET:
            field_dict["noBillNextAmount"] = no_bill_next_amount
        if no_bill_next_from is not UNSET:
            field_dict["noBillNextFrom"] = no_bill_next_from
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


        def _parse_salutation(data: object) -> EndUserSalutationType1 | EndUserSalutationType2Type1 | EndUserSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_1 = check_end_user_salutation_type_1(data)



                return salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_2_type_1 = check_end_user_salutation_type_2_type_1(data)



                return salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_3_type_1 = check_end_user_salutation_type_3_type_1(data)



                return salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSalutationType1 | EndUserSalutationType2Type1 | EndUserSalutationType3Type1 | None | Unset, data)

        salutation = _parse_salutation(d.pop("salutation", UNSET))


        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))


        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))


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


        def _parse_entity_type(data: object) -> EndUserEntityTypeType1 | EndUserEntityTypeType2Type1 | EndUserEntityTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_1 = check_end_user_entity_type_type_1(data)



                return entity_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_2_type_1 = check_end_user_entity_type_type_2_type_1(data)



                return entity_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_3_type_1 = check_end_user_entity_type_type_3_type_1(data)



                return entity_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserEntityTypeType1 | EndUserEntityTypeType2Type1 | EndUserEntityTypeType3Type1 | None | Unset, data)

        entity_type = _parse_entity_type(d.pop("entityType", UNSET))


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


        def _parse_alt_contact_salutation(data: object) -> EndUserAltContactSalutationType1 | EndUserAltContactSalutationType2Type1 | EndUserAltContactSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_1 = check_end_user_alt_contact_salutation_type_1(data)



                return alt_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_2_type_1 = check_end_user_alt_contact_salutation_type_2_type_1(data)



                return alt_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_3_type_1 = check_end_user_alt_contact_salutation_type_3_type_1(data)



                return alt_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAltContactSalutationType1 | EndUserAltContactSalutationType2Type1 | EndUserAltContactSalutationType3Type1 | None | Unset, data)

        alt_contact_salutation = _parse_alt_contact_salutation(d.pop("altContactSalutation", UNSET))


        def _parse_alt_contact_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_first_name = _parse_alt_contact_first_name(d.pop("altContactFirstName", UNSET))


        def _parse_alt_contact_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_last_name = _parse_alt_contact_last_name(d.pop("altContactLastName", UNSET))


        def _parse_alt_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_email = _parse_alt_contact_email(d.pop("altContactEmail", UNSET))


        def _parse_alt_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_phone = _parse_alt_contact_phone(d.pop("altContactPhone", UNSET))


        def _parse_billing_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_name = _parse_billing_contact_name(d.pop("billingContactName", UNSET))


        def _parse_billing_contact_salutation(data: object) -> EndUserBillingContactSalutationType1 | EndUserBillingContactSalutationType2Type1 | EndUserBillingContactSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_1 = check_end_user_billing_contact_salutation_type_1(data)



                return billing_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_2_type_1 = check_end_user_billing_contact_salutation_type_2_type_1(data)



                return billing_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_3_type_1 = check_end_user_billing_contact_salutation_type_3_type_1(data)



                return billing_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserBillingContactSalutationType1 | EndUserBillingContactSalutationType2Type1 | EndUserBillingContactSalutationType3Type1 | None | Unset, data)

        billing_contact_salutation = _parse_billing_contact_salutation(d.pop("billingContactSalutation", UNSET))


        def _parse_billing_contact_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_first_name = _parse_billing_contact_first_name(d.pop("billingContactFirstName", UNSET))


        def _parse_billing_contact_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_last_name = _parse_billing_contact_last_name(d.pop("billingContactLastName", UNSET))


        def _parse_billing_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_phone = _parse_billing_contact_phone(d.pop("billingContactPhone", UNSET))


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


        def _parse_no_delivery_reason(data: object) -> EndUserNoDeliveryReasonType1 | EndUserNoDeliveryReasonType2Type1 | EndUserNoDeliveryReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_1 = check_end_user_no_delivery_reason_type_1(data)



                return no_delivery_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_2_type_1 = check_end_user_no_delivery_reason_type_2_type_1(data)



                return no_delivery_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_3_type_1 = check_end_user_no_delivery_reason_type_3_type_1(data)



                return no_delivery_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserNoDeliveryReasonType1 | EndUserNoDeliveryReasonType2Type1 | EndUserNoDeliveryReasonType3Type1 | None | Unset, data)

        no_delivery_reason = _parse_no_delivery_reason(d.pop("noDeliveryReason", UNSET))


        def _parse_no_bill_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        no_bill_amount = _parse_no_bill_amount(d.pop("noBillAmount", UNSET))


        def _parse_no_bill_agreed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_bill_agreed_on_type_0 = datetime.date.fromisoformat(data)



                return no_bill_agreed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        no_bill_agreed_on = _parse_no_bill_agreed_on(d.pop("noBillAgreedOn", UNSET))


        def _parse_no_bill_agreed_how(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        no_bill_agreed_how = _parse_no_bill_agreed_how(d.pop("noBillAgreedHow", UNSET))


        def _parse_no_bill_next_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        no_bill_next_amount = _parse_no_bill_next_amount(d.pop("noBillNextAmount", UNSET))


        def _parse_no_bill_next_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_bill_next_from_type_0 = datetime.date.fromisoformat(data)



                return no_bill_next_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        no_bill_next_from = _parse_no_bill_next_from(d.pop("noBillNextFrom", UNSET))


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
            currency=currency,
            final_invoice_allowed=final_invoice_allowed,
            final_invoice_earliest_date=final_invoice_earliest_date,
            final_invoice_reasons=final_invoice_reasons,
            brand=brand,
            salutation=salutation,
            first_name=first_name,
            last_name=last_name,
            business_name=business_name,
            trading_name=trading_name,
            abn=abn,
            acn=acn,
            entity_type=entity_type,
            external_ref=external_ref,
            suspend_reason=suspend_reason,
            last_verified_at=last_verified_at,
            email=email,
            phone=phone,
            alt_contact_name=alt_contact_name,
            alt_contact_salutation=alt_contact_salutation,
            alt_contact_first_name=alt_contact_first_name,
            alt_contact_last_name=alt_contact_last_name,
            alt_contact_email=alt_contact_email,
            alt_contact_phone=alt_contact_phone,
            billing_contact_name=billing_contact_name,
            billing_contact_salutation=billing_contact_salutation,
            billing_contact_first_name=billing_contact_first_name,
            billing_contact_last_name=billing_contact_last_name,
            billing_contact_phone=billing_contact_phone,
            billing_email=billing_email,
            service_address=service_address,
            billing_same_as_service=billing_same_as_service,
            billing_address=billing_address,
            no_delivery_reason=no_delivery_reason,
            no_bill_amount=no_bill_amount,
            no_bill_agreed_on=no_bill_agreed_on,
            no_bill_agreed_how=no_bill_agreed_how,
            no_bill_next_amount=no_bill_next_amount,
            no_bill_next_from=no_bill_next_from,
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
