from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_retail_invoice_settings_body_added_services import check_update_retail_invoice_settings_body_added_services
from ..models.update_retail_invoice_settings_body_added_services import UpdateRetailInvoiceSettingsBodyAddedServices
from ..models.update_retail_invoice_settings_body_billing_day_rule import check_update_retail_invoice_settings_body_billing_day_rule
from ..models.update_retail_invoice_settings_body_billing_day_rule import UpdateRetailInvoiceSettingsBodyBillingDayRule
from ..models.update_retail_invoice_settings_body_default_invoice_delivery import check_update_retail_invoice_settings_body_default_invoice_delivery
from ..models.update_retail_invoice_settings_body_default_invoice_delivery import UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery
from ..models.update_retail_invoice_settings_body_default_invoice_format import check_update_retail_invoice_settings_body_default_invoice_format
from ..models.update_retail_invoice_settings_body_default_invoice_format import UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat
from ..models.update_retail_invoice_settings_body_fee_free_method_type_1 import check_update_retail_invoice_settings_body_fee_free_method_type_1
from ..models.update_retail_invoice_settings_body_fee_free_method_type_1 import UpdateRetailInvoiceSettingsBodyFeeFreeMethodType1
from ..models.update_retail_invoice_settings_body_fee_free_method_type_2_type_1 import check_update_retail_invoice_settings_body_fee_free_method_type_2_type_1
from ..models.update_retail_invoice_settings_body_fee_free_method_type_2_type_1 import UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1
from ..models.update_retail_invoice_settings_body_fee_free_method_type_3_type_1 import check_update_retail_invoice_settings_body_fee_free_method_type_3_type_1
from ..models.update_retail_invoice_settings_body_fee_free_method_type_3_type_1 import UpdateRetailInvoiceSettingsBodyFeeFreeMethodType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateRetailInvoiceSettingsBody")



@_attrs_define
class UpdateRetailInvoiceSettingsBody:
    """ 
        Attributes:
            display_name (None | str | Unset):  Example: Brandy Telecom.
            default_terms_days (int | None | Unset):  Example: 30.
            default_invoice_delivery (UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery | Unset):  Example: email.
            invoice_copy_email (None | str | Unset):  Example: accounts@brandy.example.
            default_invoice_format (UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat | Unset):  Example: detailed.
            invoice_number_prefix (None | str | Unset):  Example: BT-.
            invoice_next_number (int | None | Unset):  Example: 1042.
            remittance_text (None | str | Unset):  Example: BSB 062-000, account 1234 5678..
            bpay_biller_code (None | str | Unset): Your own BPAY biller code, 3 to 10 digits. Spaces are allowed and
                removed, so `12 3456` is stored as `123456`. Example: 123456.
            fee_free_method (None | Unset | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType1 |
                UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1 |
                UpdateRetailInvoiceSettingsBodyFeeFreeMethodType3Type1): Must be a method your end users can pay by now,
                counting the payment details in this same request: any other is a 422 on this field. Example: bank_transfer.
            other_payment_charges (None | str | Unset):  Example: Card payments have a 1% fee..
            usage_instructions (None | str | Unset):  Example: Call us on 1300 000 000 for your usage..
            gst_registered (bool | Unset): Whether your business is registered for GST. False: your end-user invoices charge
                no GST and are headed Invoice. It is one setting for your whole account, so it applies to every brand. An API
                key for one brand that sends it gets a 403, and nothing in the request is saved. Example: True.
            billing_day_rule (UpdateRetailInvoiceSettingsBodyBillingDayRule | Unset):  Example: fixed.
            billing_day (int | None | Unset): Only with the `fixed` rule, sent here or already set. Example: 15.
            added_services (UpdateRetailInvoiceSettingsBodyAddedServices | Unset):  Example: next_bill.
     """

    display_name: None | str | Unset = UNSET
    default_terms_days: int | None | Unset = UNSET
    default_invoice_delivery: UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery | Unset = UNSET
    invoice_copy_email: None | str | Unset = UNSET
    default_invoice_format: UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat | Unset = UNSET
    invoice_number_prefix: None | str | Unset = UNSET
    invoice_next_number: int | None | Unset = UNSET
    remittance_text: None | str | Unset = UNSET
    bpay_biller_code: None | str | Unset = UNSET
    fee_free_method: None | Unset | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType3Type1 = UNSET
    other_payment_charges: None | str | Unset = UNSET
    usage_instructions: None | str | Unset = UNSET
    gst_registered: bool | Unset = UNSET
    billing_day_rule: UpdateRetailInvoiceSettingsBodyBillingDayRule | Unset = UNSET
    billing_day: int | None | Unset = UNSET
    added_services: UpdateRetailInvoiceSettingsBodyAddedServices | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        default_terms_days: int | None | Unset
        if isinstance(self.default_terms_days, Unset):
            default_terms_days = UNSET
        else:
            default_terms_days = self.default_terms_days

        default_invoice_delivery: str | Unset = UNSET
        if not isinstance(self.default_invoice_delivery, Unset):
            default_invoice_delivery = self.default_invoice_delivery


        invoice_copy_email: None | str | Unset
        if isinstance(self.invoice_copy_email, Unset):
            invoice_copy_email = UNSET
        else:
            invoice_copy_email = self.invoice_copy_email

        default_invoice_format: str | Unset = UNSET
        if not isinstance(self.default_invoice_format, Unset):
            default_invoice_format = self.default_invoice_format


        invoice_number_prefix: None | str | Unset
        if isinstance(self.invoice_number_prefix, Unset):
            invoice_number_prefix = UNSET
        else:
            invoice_number_prefix = self.invoice_number_prefix

        invoice_next_number: int | None | Unset
        if isinstance(self.invoice_next_number, Unset):
            invoice_next_number = UNSET
        else:
            invoice_next_number = self.invoice_next_number

        remittance_text: None | str | Unset
        if isinstance(self.remittance_text, Unset):
            remittance_text = UNSET
        else:
            remittance_text = self.remittance_text

        bpay_biller_code: None | str | Unset
        if isinstance(self.bpay_biller_code, Unset):
            bpay_biller_code = UNSET
        else:
            bpay_biller_code = self.bpay_biller_code

        fee_free_method: None | str | Unset
        if isinstance(self.fee_free_method, Unset):
            fee_free_method = UNSET
        elif isinstance(self.fee_free_method, str):
            fee_free_method = self.fee_free_method
        elif isinstance(self.fee_free_method, str):
            fee_free_method = self.fee_free_method
        elif isinstance(self.fee_free_method, str):
            fee_free_method = self.fee_free_method
        else:
            fee_free_method = self.fee_free_method

        other_payment_charges: None | str | Unset
        if isinstance(self.other_payment_charges, Unset):
            other_payment_charges = UNSET
        else:
            other_payment_charges = self.other_payment_charges

        usage_instructions: None | str | Unset
        if isinstance(self.usage_instructions, Unset):
            usage_instructions = UNSET
        else:
            usage_instructions = self.usage_instructions

        gst_registered = self.gst_registered

        billing_day_rule: str | Unset = UNSET
        if not isinstance(self.billing_day_rule, Unset):
            billing_day_rule = self.billing_day_rule


        billing_day: int | None | Unset
        if isinstance(self.billing_day, Unset):
            billing_day = UNSET
        else:
            billing_day = self.billing_day

        added_services: str | Unset = UNSET
        if not isinstance(self.added_services, Unset):
            added_services = self.added_services



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if default_terms_days is not UNSET:
            field_dict["defaultTermsDays"] = default_terms_days
        if default_invoice_delivery is not UNSET:
            field_dict["defaultInvoiceDelivery"] = default_invoice_delivery
        if invoice_copy_email is not UNSET:
            field_dict["invoiceCopyEmail"] = invoice_copy_email
        if default_invoice_format is not UNSET:
            field_dict["defaultInvoiceFormat"] = default_invoice_format
        if invoice_number_prefix is not UNSET:
            field_dict["invoiceNumberPrefix"] = invoice_number_prefix
        if invoice_next_number is not UNSET:
            field_dict["invoiceNextNumber"] = invoice_next_number
        if remittance_text is not UNSET:
            field_dict["remittanceText"] = remittance_text
        if bpay_biller_code is not UNSET:
            field_dict["bpayBillerCode"] = bpay_biller_code
        if fee_free_method is not UNSET:
            field_dict["feeFreeMethod"] = fee_free_method
        if other_payment_charges is not UNSET:
            field_dict["otherPaymentCharges"] = other_payment_charges
        if usage_instructions is not UNSET:
            field_dict["usageInstructions"] = usage_instructions
        if gst_registered is not UNSET:
            field_dict["gstRegistered"] = gst_registered
        if billing_day_rule is not UNSET:
            field_dict["billingDayRule"] = billing_day_rule
        if billing_day is not UNSET:
            field_dict["billingDay"] = billing_day
        if added_services is not UNSET:
            field_dict["addedServices"] = added_services

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))


        def _parse_default_terms_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_terms_days = _parse_default_terms_days(d.pop("defaultTermsDays", UNSET))


        _default_invoice_delivery = d.pop("defaultInvoiceDelivery", UNSET)
        default_invoice_delivery: UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery | Unset
        if isinstance(_default_invoice_delivery,  Unset):
            default_invoice_delivery = UNSET
        else:
            default_invoice_delivery = check_update_retail_invoice_settings_body_default_invoice_delivery(_default_invoice_delivery)




        def _parse_invoice_copy_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_copy_email = _parse_invoice_copy_email(d.pop("invoiceCopyEmail", UNSET))


        _default_invoice_format = d.pop("defaultInvoiceFormat", UNSET)
        default_invoice_format: UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat | Unset
        if isinstance(_default_invoice_format,  Unset):
            default_invoice_format = UNSET
        else:
            default_invoice_format = check_update_retail_invoice_settings_body_default_invoice_format(_default_invoice_format)




        def _parse_invoice_number_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number_prefix = _parse_invoice_number_prefix(d.pop("invoiceNumberPrefix", UNSET))


        def _parse_invoice_next_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_next_number = _parse_invoice_next_number(d.pop("invoiceNextNumber", UNSET))


        def _parse_remittance_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remittance_text = _parse_remittance_text(d.pop("remittanceText", UNSET))


        def _parse_bpay_biller_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bpay_biller_code = _parse_bpay_biller_code(d.pop("bpayBillerCode", UNSET))


        def _parse_fee_free_method(data: object) -> None | Unset | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fee_free_method_type_1 = check_update_retail_invoice_settings_body_fee_free_method_type_1(data)



                return fee_free_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fee_free_method_type_2_type_1 = check_update_retail_invoice_settings_body_fee_free_method_type_2_type_1(data)



                return fee_free_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fee_free_method_type_3_type_1 = check_update_retail_invoice_settings_body_fee_free_method_type_3_type_1(data)



                return fee_free_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1 | UpdateRetailInvoiceSettingsBodyFeeFreeMethodType3Type1, data)

        fee_free_method = _parse_fee_free_method(d.pop("feeFreeMethod", UNSET))


        def _parse_other_payment_charges(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_payment_charges = _parse_other_payment_charges(d.pop("otherPaymentCharges", UNSET))


        def _parse_usage_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_instructions = _parse_usage_instructions(d.pop("usageInstructions", UNSET))


        gst_registered = d.pop("gstRegistered", UNSET)

        _billing_day_rule = d.pop("billingDayRule", UNSET)
        billing_day_rule: UpdateRetailInvoiceSettingsBodyBillingDayRule | Unset
        if isinstance(_billing_day_rule,  Unset):
            billing_day_rule = UNSET
        else:
            billing_day_rule = check_update_retail_invoice_settings_body_billing_day_rule(_billing_day_rule)




        def _parse_billing_day(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        billing_day = _parse_billing_day(d.pop("billingDay", UNSET))


        _added_services = d.pop("addedServices", UNSET)
        added_services: UpdateRetailInvoiceSettingsBodyAddedServices | Unset
        if isinstance(_added_services,  Unset):
            added_services = UNSET
        else:
            added_services = check_update_retail_invoice_settings_body_added_services(_added_services)




        update_retail_invoice_settings_body = cls(
            display_name=display_name,
            default_terms_days=default_terms_days,
            default_invoice_delivery=default_invoice_delivery,
            invoice_copy_email=invoice_copy_email,
            default_invoice_format=default_invoice_format,
            invoice_number_prefix=invoice_number_prefix,
            invoice_next_number=invoice_next_number,
            remittance_text=remittance_text,
            bpay_biller_code=bpay_biller_code,
            fee_free_method=fee_free_method,
            other_payment_charges=other_payment_charges,
            usage_instructions=usage_instructions,
            gst_registered=gst_registered,
            billing_day_rule=billing_day_rule,
            billing_day=billing_day,
            added_services=added_services,
        )


        update_retail_invoice_settings_body.additional_properties = d
        return update_retail_invoice_settings_body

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
