from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_retail_invoice_settings_body_default_invoice_delivery import check_update_retail_invoice_settings_body_default_invoice_delivery
from ..models.update_retail_invoice_settings_body_default_invoice_delivery import UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery
from ..models.update_retail_invoice_settings_body_default_invoice_format import check_update_retail_invoice_settings_body_default_invoice_format
from ..models.update_retail_invoice_settings_body_default_invoice_format import UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateRetailInvoiceSettingsBody")



@_attrs_define
class UpdateRetailInvoiceSettingsBody:
    """ 
        Attributes:
            display_name (None | str | Unset):  Example: Brandy Telecom.
            abn (None | str | Unset): 11 digits that pass the ATO check digit, and your account's ABN: any other is a 422 on
                this field. Spaces are allowed. Example: 51 824 753 556.
            default_terms_days (int | None | Unset):  Example: 30.
            default_invoice_delivery (UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery | Unset):  Example: email.
            invoice_copy_email (None | str | Unset):  Example: accounts@brandy.example.
            default_invoice_format (UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat | Unset):  Example: detailed.
            invoice_number_prefix (None | str | Unset):  Example: BT-.
            invoice_next_number (int | None | Unset):  Example: 1042.
            remittance_text (None | str | Unset):  Example: BSB 062-000, account 1234 5678..
            bpay_biller_code (None | str | Unset): Your own BPAY biller code, 3 to 10 digits. Spaces are allowed and
                removed, so `12 3456` is stored as `123456`. Example: 123456.
            gst_registered (bool | Unset): Whether your business is registered for GST. False: your end-user invoices charge
                no GST and are headed Invoice. Example: True.
     """

    display_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    default_terms_days: int | None | Unset = UNSET
    default_invoice_delivery: UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery | Unset = UNSET
    invoice_copy_email: None | str | Unset = UNSET
    default_invoice_format: UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat | Unset = UNSET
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


        gst_registered = d.pop("gstRegistered", UNSET)

        update_retail_invoice_settings_body = cls(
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
