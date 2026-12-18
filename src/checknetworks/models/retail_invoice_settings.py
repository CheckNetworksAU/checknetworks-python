from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_invoice_settings_default_invoice_delivery import check_retail_invoice_settings_default_invoice_delivery
from ..models.retail_invoice_settings_default_invoice_delivery import RetailInvoiceSettingsDefaultInvoiceDelivery
from ..models.retail_invoice_settings_default_invoice_format import check_retail_invoice_settings_default_invoice_format
from ..models.retail_invoice_settings_default_invoice_format import RetailInvoiceSettingsDefaultInvoiceFormat
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RetailInvoiceSettings")



@_attrs_define
class RetailInvoiceSettings:
    """ The settings printed on every invoice to your end users, as Retail Settings sets them in the portal. The logo is set
    under the portal's branding and domain settings, not here.

        Attributes:
            display_name (None | str | Unset): The business name your end-user invoices are issued by. Null for your
                account's name. Example: Brandy Telecom.
            abn (None | str | Unset): Your ABN, printed on each tax invoice. It is 11 digits and must pass the ATO check
                digit. It must be your account's ABN, the one we checked with the ABR; null prints your account's ABN. You may
                send spaces when you write it. We store bare digits. Example: 51824753556.
            default_terms_days (int | None | Unset): Days to pay for an end user with no terms of its own. Null for 14 days.
                Example: 30.
            default_invoice_delivery (RetailInvoiceSettingsDefaultInvoiceDelivery | Unset): The invoice delivery a new end
                user starts with. Example: email.
            invoice_copy_email (None | str | Unset): Blind-copied on each end-user invoice email. Null sends no copy.
                Example: accounts@brandy.example.
            default_invoice_format (RetailInvoiceSettingsDefaultInvoiceFormat | Unset): Summary or detailed invoices, for an
                end user with no choice of its own. Detailed lists each call under its usage line. Example: summary.
            invoice_number_prefix (None | str | Unset): Leads every end-user invoice and credit note number. Null for none.
                Example: BT-.
            invoice_next_number (int | None | Unset): The next number of one running sequence across all your end users. It
                is shared by invoices and credit notes. Null numbers each invoice by end user and month. Each bill run moves it
                on. Example: 1042.
            remittance_text (None | str | Unset): The bank transfer details printed on each invoice. Example: BSB 062-000,
                account 1234 5678, reference your invoice number..
            bpay_biller_code (None | str | Unset): Your own BPAY biller code, 3 to 10 digits. Example: 123456.
            gst_registered (bool | Unset): Whether your business is registered for GST. False: your end-user invoices charge
                no GST and are headed Invoice. Example: True.
     """

    display_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    default_terms_days: int | None | Unset = UNSET
    default_invoice_delivery: RetailInvoiceSettingsDefaultInvoiceDelivery | Unset = UNSET
    invoice_copy_email: None | str | Unset = UNSET
    default_invoice_format: RetailInvoiceSettingsDefaultInvoiceFormat | Unset = UNSET
    invoice_number_prefix: None | str | Unset = UNSET
    invoice_next_number: int | None | Unset = UNSET
    remittance_text: None | str | Unset = UNSET
    bpay_biller_code: None | str | Unset = UNSET
    gst_registered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        abn: None | str | Unset
        if isinstance(self.abn, Unset):
            abn = UNSET
        else:
            abn = self.abn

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

        gst_registered = self.gst_registered


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if abn is not UNSET:
            field_dict["abn"] = abn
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
        if gst_registered is not UNSET:
            field_dict["gstRegistered"] = gst_registered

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


        def _parse_abn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abn = _parse_abn(d.pop("abn", UNSET))


        def _parse_default_terms_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_terms_days = _parse_default_terms_days(d.pop("defaultTermsDays", UNSET))


        _default_invoice_delivery = d.pop("defaultInvoiceDelivery", UNSET)
        default_invoice_delivery: RetailInvoiceSettingsDefaultInvoiceDelivery | Unset
        if isinstance(_default_invoice_delivery,  Unset):
            default_invoice_delivery = UNSET
        else:
            default_invoice_delivery = check_retail_invoice_settings_default_invoice_delivery(_default_invoice_delivery)




        def _parse_invoice_copy_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_copy_email = _parse_invoice_copy_email(d.pop("invoiceCopyEmail", UNSET))


        _default_invoice_format = d.pop("defaultInvoiceFormat", UNSET)
        default_invoice_format: RetailInvoiceSettingsDefaultInvoiceFormat | Unset
        if isinstance(_default_invoice_format,  Unset):
            default_invoice_format = UNSET
        else:
            default_invoice_format = check_retail_invoice_settings_default_invoice_format(_default_invoice_format)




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


        gst_registered = d.pop("gstRegistered", UNSET)

        retail_invoice_settings = cls(
            display_name=display_name,
            abn=abn,
            default_terms_days=default_terms_days,
            default_invoice_delivery=default_invoice_delivery,
            invoice_copy_email=invoice_copy_email,
            default_invoice_format=default_invoice_format,
            invoice_number_prefix=invoice_number_prefix,
            invoice_next_number=invoice_next_number,
            remittance_text=remittance_text,
            bpay_biller_code=bpay_biller_code,
            gst_registered=gst_registered,
        )


        retail_invoice_settings.additional_properties = d
        return retail_invoice_settings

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
