from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_body_type import check_create_end_user_body_type
from ..models.create_end_user_body_type import CreateEndUserBodyType
from ..models.end_user_details_alt_contact_salutation_type_1 import check_end_user_details_alt_contact_salutation_type_1
from ..models.end_user_details_alt_contact_salutation_type_1 import EndUserDetailsAltContactSalutationType1
from ..models.end_user_details_alt_contact_salutation_type_2_type_1 import check_end_user_details_alt_contact_salutation_type_2_type_1
from ..models.end_user_details_alt_contact_salutation_type_2_type_1 import EndUserDetailsAltContactSalutationType2Type1
from ..models.end_user_details_alt_contact_salutation_type_3_type_1 import check_end_user_details_alt_contact_salutation_type_3_type_1
from ..models.end_user_details_alt_contact_salutation_type_3_type_1 import EndUserDetailsAltContactSalutationType3Type1
from ..models.end_user_details_billing_contact_salutation_type_1 import check_end_user_details_billing_contact_salutation_type_1
from ..models.end_user_details_billing_contact_salutation_type_1 import EndUserDetailsBillingContactSalutationType1
from ..models.end_user_details_billing_contact_salutation_type_2_type_1 import check_end_user_details_billing_contact_salutation_type_2_type_1
from ..models.end_user_details_billing_contact_salutation_type_2_type_1 import EndUserDetailsBillingContactSalutationType2Type1
from ..models.end_user_details_billing_contact_salutation_type_3_type_1 import check_end_user_details_billing_contact_salutation_type_3_type_1
from ..models.end_user_details_billing_contact_salutation_type_3_type_1 import EndUserDetailsBillingContactSalutationType3Type1
from ..models.end_user_details_entity_type_type_1 import check_end_user_details_entity_type_type_1
from ..models.end_user_details_entity_type_type_1 import EndUserDetailsEntityTypeType1
from ..models.end_user_details_entity_type_type_2_type_1 import check_end_user_details_entity_type_type_2_type_1
from ..models.end_user_details_entity_type_type_2_type_1 import EndUserDetailsEntityTypeType2Type1
from ..models.end_user_details_entity_type_type_3_type_1 import check_end_user_details_entity_type_type_3_type_1
from ..models.end_user_details_entity_type_type_3_type_1 import EndUserDetailsEntityTypeType3Type1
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
from ..models.end_user_details_no_delivery_reason_type_1 import check_end_user_details_no_delivery_reason_type_1
from ..models.end_user_details_no_delivery_reason_type_1 import EndUserDetailsNoDeliveryReasonType1
from ..models.end_user_details_no_delivery_reason_type_2_type_1 import check_end_user_details_no_delivery_reason_type_2_type_1
from ..models.end_user_details_no_delivery_reason_type_2_type_1 import EndUserDetailsNoDeliveryReasonType2Type1
from ..models.end_user_details_no_delivery_reason_type_3_type_1 import check_end_user_details_no_delivery_reason_type_3_type_1
from ..models.end_user_details_no_delivery_reason_type_3_type_1 import EndUserDetailsNoDeliveryReasonType3Type1
from ..models.end_user_details_salutation_type_1 import check_end_user_details_salutation_type_1
from ..models.end_user_details_salutation_type_1 import EndUserDetailsSalutationType1
from ..models.end_user_details_salutation_type_2_type_1 import check_end_user_details_salutation_type_2_type_1
from ..models.end_user_details_salutation_type_2_type_1 import EndUserDetailsSalutationType2Type1
from ..models.end_user_details_salutation_type_3_type_1 import check_end_user_details_salutation_type_3_type_1
from ..models.end_user_details_salutation_type_3_type_1 import EndUserDetailsSalutationType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="CreateEndUserBody")



@_attrs_define
class CreateEndUserBody:
    """ 
        Attributes:
            type_ (CreateEndUserBodyType):
            name (str | Unset): The full name, in place of `firstName` and `lastName`. We split it at its last space.
                Ignored when either of them is sent. Sent back unchanged on an update, it changes nothing. Example: Jane
                Citizen.
            salutation (EndUserDetailsSalutationType1 | EndUserDetailsSalutationType2Type1 |
                EndUserDetailsSalutationType3Type1 | None | Unset):
            first_name (str | Unset): The person's first name, or the contact's for a business. On a create, send it with
                `lastName`. On an update, one sent alone leaves the other as it is. The two together can be at most 254
                characters. Example: Jane.
            last_name (str | Unset):  Example: Citizen.
            business_name (None | str | Unset): The legal business name. Required for a business end user. Ignored for a
                residential one.
            trading_name (None | str | Unset): Kept for a business end user only.
            abn (None | str | Unset): An ABN, checked with the ATO check digit. Spaces are allowed. Kept for a business end
                user only. Example: 51 824 753 556.
            acn (None | str | Unset): Kept for a business end user only.
            entity_type (EndUserDetailsEntityTypeType1 | EndUserDetailsEntityTypeType2Type1 |
                EndUserDetailsEntityTypeType3Type1 | None | Unset): What kind of legal entity the business is. Kept for a
                business end user only.
            external_ref (None | str | Unset): Your own reference for the end user, such as its id in your CRM. It is unique
                on your account: one another of your end users holds, archived or not, is a 422. Matched exactly. Null or an
                empty string clears it.
            email (None | str | Unset):
            phone (None | str | Unset):
            alt_contact_name (None | str | Unset): The secondary contact's full name, in place of `altContactFirstName` and
                `altContactLastName`. We split it at its last space. Ignored when either of them is sent.
            alt_contact_salutation (EndUserDetailsAltContactSalutationType1 | EndUserDetailsAltContactSalutationType2Type1 |
                EndUserDetailsAltContactSalutationType3Type1 | None | Unset):
            alt_contact_first_name (None | str | Unset): The secondary contact's first name. A field of the secondary
                contact you leave out stays as it is. With its name, email and phone all null, the secondary contact is removed.
            alt_contact_last_name (None | str | Unset):
            alt_contact_email (None | str | Unset):
            alt_contact_phone (None | str | Unset):
            billing_contact_name (None | str | Unset): The billing contact's full name, in place of
                `billingContactFirstName` and `billingContactLastName`. We split it at its last space. Ignored when either of
                them is sent.
            billing_contact_salutation (EndUserDetailsBillingContactSalutationType1 |
                EndUserDetailsBillingContactSalutationType2Type1 | EndUserDetailsBillingContactSalutationType3Type1 | None |
                Unset):
            billing_contact_first_name (None | str | Unset): The first name of the billing contact, the person their
                invoices and payment reminders go to. A field of the billing contact you leave out stays as it is. With its
                name, phone and `billingEmail` all null, that is the end user's own contact.
            billing_contact_last_name (None | str | Unset):
            billing_contact_phone (None | str | Unset):
            billing_email (None | str | Unset): The billing contact's email. Null sends bills to `email`.
            invoice_delivery (EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 |
                EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset): How their bills are sent. On a create, left out or null
                takes your
                default. `none` needs a `noDeliveryReason`. We email an end user who has
                been billed when this changes.
            no_delivery_reason (EndUserDetailsNoDeliveryReasonType1 | EndUserDetailsNoDeliveryReasonType2Type1 |
                EndUserDetailsNoDeliveryReasonType3Type1 | None | Unset): Why no bill is delivered. Send it with
                `invoiceDelivery` of `none`.
                `external` means you send the bill yourself, from your own system or
                your PSA. `no_bill` means no bill is issued. It is a 422 unless the end
                user pays automatically and you send `noBillAmount`, `noBillAgreedOn`
                and `noBillAgreedHow`. A new end user cannot start on it.
            no_bill_amount (float | None | str | Unset): The fixed amount the end user pays each month, in dollars including
                GST. For `no_bill` only. A changed amount starts with the first billing
                period at least 10 working days away, and we email the end user now.
                 Example: 89.00.
            no_bill_agreed_on (datetime.date | None | Unset): The day the end user agreed to get no bill. For `no_bill`
                only.
            no_bill_agreed_how (None | str | Unset): How they agreed. For `no_bill` only. Example: Signed order form.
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
            brand (None | Unset | UUID): The brand they are a customer of, by its id from `GET /brands`. A key for one brand
                uses its own. With several brands and none named, the end user has no brand and is on your parent account.
            service_address (EndUserAddress | None | Unset): Optional. Each service takes its own address when you order it.
            billing_address (EndUserAddress | None | Unset): Printed on their bills. Left out or null, bills use
                `serviceAddress` if there is one.
     """

    type_: CreateEndUserBodyType
    name: str | Unset = UNSET
    salutation: EndUserDetailsSalutationType1 | EndUserDetailsSalutationType2Type1 | EndUserDetailsSalutationType3Type1 | None | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    business_name: None | str | Unset = UNSET
    trading_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    acn: None | str | Unset = UNSET
    entity_type: EndUserDetailsEntityTypeType1 | EndUserDetailsEntityTypeType2Type1 | EndUserDetailsEntityTypeType3Type1 | None | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    alt_contact_name: None | str | Unset = UNSET
    alt_contact_salutation: EndUserDetailsAltContactSalutationType1 | EndUserDetailsAltContactSalutationType2Type1 | EndUserDetailsAltContactSalutationType3Type1 | None | Unset = UNSET
    alt_contact_first_name: None | str | Unset = UNSET
    alt_contact_last_name: None | str | Unset = UNSET
    alt_contact_email: None | str | Unset = UNSET
    alt_contact_phone: None | str | Unset = UNSET
    billing_contact_name: None | str | Unset = UNSET
    billing_contact_salutation: EndUserDetailsBillingContactSalutationType1 | EndUserDetailsBillingContactSalutationType2Type1 | EndUserDetailsBillingContactSalutationType3Type1 | None | Unset = UNSET
    billing_contact_first_name: None | str | Unset = UNSET
    billing_contact_last_name: None | str | Unset = UNSET
    billing_contact_phone: None | str | Unset = UNSET
    billing_email: None | str | Unset = UNSET
    invoice_delivery: EndUserDetailsInvoiceDeliveryType1 | EndUserDetailsInvoiceDeliveryType2Type1 | EndUserDetailsInvoiceDeliveryType3Type1 | None | Unset = UNSET
    no_delivery_reason: EndUserDetailsNoDeliveryReasonType1 | EndUserDetailsNoDeliveryReasonType2Type1 | EndUserDetailsNoDeliveryReasonType3Type1 | None | Unset = UNSET
    no_bill_amount: float | None | str | Unset = UNSET
    no_bill_agreed_on: datetime.date | None | Unset = UNSET
    no_bill_agreed_how: None | str | Unset = UNSET
    payment_terms_days: int | None | Unset = UNSET
    invoice_format: EndUserDetailsInvoiceFormatType1 | EndUserDetailsInvoiceFormatType2Type1 | EndUserDetailsInvoiceFormatType3Type1 | None | Unset = UNSET
    credit_limit: float | None | str | Unset = UNSET
    spend_limit: float | None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    service_address: EndUserAddress | None | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        type_: str = self.type_

        name = self.name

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

        first_name = self.first_name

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

        no_bill_amount: float | None | str | Unset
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

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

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
            "type": type_,
        })
        if name is not UNSET:
            field_dict["name"] = name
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
        if invoice_delivery is not UNSET:
            field_dict["invoiceDelivery"] = invoice_delivery
        if no_delivery_reason is not UNSET:
            field_dict["noDeliveryReason"] = no_delivery_reason
        if no_bill_amount is not UNSET:
            field_dict["noBillAmount"] = no_bill_amount
        if no_bill_agreed_on is not UNSET:
            field_dict["noBillAgreedOn"] = no_bill_agreed_on
        if no_bill_agreed_how is not UNSET:
            field_dict["noBillAgreedHow"] = no_bill_agreed_how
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
        if brand is not UNSET:
            field_dict["brand"] = brand
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        type_ = check_create_end_user_body_type(d.pop("type"))




        name = d.pop("name", UNSET)

        def _parse_salutation(data: object) -> EndUserDetailsSalutationType1 | EndUserDetailsSalutationType2Type1 | EndUserDetailsSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_1 = check_end_user_details_salutation_type_1(data)



                return salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_2_type_1 = check_end_user_details_salutation_type_2_type_1(data)



                return salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                salutation_type_3_type_1 = check_end_user_details_salutation_type_3_type_1(data)



                return salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsSalutationType1 | EndUserDetailsSalutationType2Type1 | EndUserDetailsSalutationType3Type1 | None | Unset, data)

        salutation = _parse_salutation(d.pop("salutation", UNSET))


        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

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


        def _parse_entity_type(data: object) -> EndUserDetailsEntityTypeType1 | EndUserDetailsEntityTypeType2Type1 | EndUserDetailsEntityTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_1 = check_end_user_details_entity_type_type_1(data)



                return entity_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_2_type_1 = check_end_user_details_entity_type_type_2_type_1(data)



                return entity_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entity_type_type_3_type_1 = check_end_user_details_entity_type_type_3_type_1(data)



                return entity_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsEntityTypeType1 | EndUserDetailsEntityTypeType2Type1 | EndUserDetailsEntityTypeType3Type1 | None | Unset, data)

        entity_type = _parse_entity_type(d.pop("entityType", UNSET))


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


        def _parse_alt_contact_salutation(data: object) -> EndUserDetailsAltContactSalutationType1 | EndUserDetailsAltContactSalutationType2Type1 | EndUserDetailsAltContactSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_1 = check_end_user_details_alt_contact_salutation_type_1(data)



                return alt_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_2_type_1 = check_end_user_details_alt_contact_salutation_type_2_type_1(data)



                return alt_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_3_type_1 = check_end_user_details_alt_contact_salutation_type_3_type_1(data)



                return alt_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsAltContactSalutationType1 | EndUserDetailsAltContactSalutationType2Type1 | EndUserDetailsAltContactSalutationType3Type1 | None | Unset, data)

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


        def _parse_billing_contact_salutation(data: object) -> EndUserDetailsBillingContactSalutationType1 | EndUserDetailsBillingContactSalutationType2Type1 | EndUserDetailsBillingContactSalutationType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_1 = check_end_user_details_billing_contact_salutation_type_1(data)



                return billing_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_2_type_1 = check_end_user_details_billing_contact_salutation_type_2_type_1(data)



                return billing_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_3_type_1 = check_end_user_details_billing_contact_salutation_type_3_type_1(data)



                return billing_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsBillingContactSalutationType1 | EndUserDetailsBillingContactSalutationType2Type1 | EndUserDetailsBillingContactSalutationType3Type1 | None | Unset, data)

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


        def _parse_no_delivery_reason(data: object) -> EndUserDetailsNoDeliveryReasonType1 | EndUserDetailsNoDeliveryReasonType2Type1 | EndUserDetailsNoDeliveryReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_1 = check_end_user_details_no_delivery_reason_type_1(data)



                return no_delivery_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_2_type_1 = check_end_user_details_no_delivery_reason_type_2_type_1(data)



                return no_delivery_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_delivery_reason_type_3_type_1 = check_end_user_details_no_delivery_reason_type_3_type_1(data)



                return no_delivery_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDetailsNoDeliveryReasonType1 | EndUserDetailsNoDeliveryReasonType2Type1 | EndUserDetailsNoDeliveryReasonType3Type1 | None | Unset, data)

        no_delivery_reason = _parse_no_delivery_reason(d.pop("noDeliveryReason", UNSET))


        def _parse_no_bill_amount(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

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


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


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
            type_=type_,
            name=name,
            salutation=salutation,
            first_name=first_name,
            last_name=last_name,
            business_name=business_name,
            trading_name=trading_name,
            abn=abn,
            acn=acn,
            entity_type=entity_type,
            external_ref=external_ref,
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
            invoice_delivery=invoice_delivery,
            no_delivery_reason=no_delivery_reason,
            no_bill_amount=no_bill_amount,
            no_bill_agreed_on=no_bill_agreed_on,
            no_bill_agreed_how=no_bill_agreed_how,
            payment_terms_days=payment_terms_days,
            invoice_format=invoice_format,
            credit_limit=credit_limit,
            spend_limit=spend_limit,
            notes=notes,
            brand=brand,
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
