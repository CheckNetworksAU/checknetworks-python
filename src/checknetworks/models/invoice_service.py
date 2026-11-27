from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.invoice_service_service_type_type_1 import check_invoice_service_service_type_type_1
from ..models.invoice_service_service_type_type_1 import InvoiceServiceServiceTypeType1
from ..models.invoice_service_service_type_type_2_type_1 import check_invoice_service_service_type_type_2_type_1
from ..models.invoice_service_service_type_type_2_type_1 import InvoiceServiceServiceTypeType2Type1
from ..models.invoice_service_service_type_type_3_type_1 import check_invoice_service_service_type_type_3_type_1
from ..models.invoice_service_service_type_type_3_type_1 import InvoiceServiceServiceTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="InvoiceService")



@_attrs_define
class InvoiceService:
    """ A service's place on one owner's invoice. It has an invoice group, at most one, and its own billing label, PO number
    and cost centre. These override the group's. The service is named as invoice lines name it.

        Attributes:
            service_type (InvoiceServiceServiceTypeType1 | InvoiceServiceServiceTypeType2Type1 |
                InvoiceServiceServiceTypeType3Type1 | None | Unset):  Example: data_service.
            service_ref (None | str | Unset):  Example: AVC000123456789.
            end_user (None | str | Unset): The number of the end user the service is set on, if any. Example: 100245.
            product (None | str | Unset):  Example: nbn 100/20.
            invoice_group_id (None | Unset | UUID): The group the service is in, by its public id. Null for none. That
                service prints under Other. Example: 8d3f1a62-4c9e-4b07-a2d5-6e1b9c7f3a48.
            invoice_group (None | str | Unset):  Example: Brisbane office.
            invoice_label (None | str | Unset): The service's own billing label, printed with its lines. Example: Reception.
            po_number (None | str | Unset): The service's own PO number. Null uses its group's.
            cost_centre (None | str | Unset): The service's own cost centre. Null uses its group's. Example: CC-305.
     """

    service_type: InvoiceServiceServiceTypeType1 | InvoiceServiceServiceTypeType2Type1 | InvoiceServiceServiceTypeType3Type1 | None | Unset = UNSET
    service_ref: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    product: None | str | Unset = UNSET
    invoice_group_id: None | Unset | UUID = UNSET
    invoice_group: None | str | Unset = UNSET
    invoice_label: None | str | Unset = UNSET
    po_number: None | str | Unset = UNSET
    cost_centre: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        else:
            service_type = self.service_type

        service_ref: None | str | Unset
        if isinstance(self.service_ref, Unset):
            service_ref = UNSET
        else:
            service_ref = self.service_ref

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        product: None | str | Unset
        if isinstance(self.product, Unset):
            product = UNSET
        else:
            product = self.product

        invoice_group_id: None | str | Unset
        if isinstance(self.invoice_group_id, Unset):
            invoice_group_id = UNSET
        elif isinstance(self.invoice_group_id, UUID):
            invoice_group_id = str(self.invoice_group_id)
        else:
            invoice_group_id = self.invoice_group_id

        invoice_group: None | str | Unset
        if isinstance(self.invoice_group, Unset):
            invoice_group = UNSET
        else:
            invoice_group = self.invoice_group

        invoice_label: None | str | Unset
        if isinstance(self.invoice_label, Unset):
            invoice_label = UNSET
        else:
            invoice_label = self.invoice_label

        po_number: None | str | Unset
        if isinstance(self.po_number, Unset):
            po_number = UNSET
        else:
            po_number = self.po_number

        cost_centre: None | str | Unset
        if isinstance(self.cost_centre, Unset):
            cost_centre = UNSET
        else:
            cost_centre = self.cost_centre


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if product is not UNSET:
            field_dict["product"] = product
        if invoice_group_id is not UNSET:
            field_dict["invoiceGroupId"] = invoice_group_id
        if invoice_group is not UNSET:
            field_dict["invoiceGroup"] = invoice_group
        if invoice_label is not UNSET:
            field_dict["invoiceLabel"] = invoice_label
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if cost_centre is not UNSET:
            field_dict["costCentre"] = cost_centre

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_type(data: object) -> InvoiceServiceServiceTypeType1 | InvoiceServiceServiceTypeType2Type1 | InvoiceServiceServiceTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_1 = check_invoice_service_service_type_type_1(data)



                return service_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_2_type_1 = check_invoice_service_service_type_type_2_type_1(data)



                return service_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_3_type_1 = check_invoice_service_service_type_type_3_type_1(data)



                return service_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InvoiceServiceServiceTypeType1 | InvoiceServiceServiceTypeType2Type1 | InvoiceServiceServiceTypeType3Type1 | None | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


        def _parse_service_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_ref = _parse_service_ref(d.pop("serviceRef", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_product(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product = _parse_product(d.pop("product", UNSET))


        def _parse_invoice_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_group_id_type_0 = UUID(data)



                return invoice_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        invoice_group_id = _parse_invoice_group_id(d.pop("invoiceGroupId", UNSET))


        def _parse_invoice_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_group = _parse_invoice_group(d.pop("invoiceGroup", UNSET))


        def _parse_invoice_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_label = _parse_invoice_label(d.pop("invoiceLabel", UNSET))


        def _parse_po_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        po_number = _parse_po_number(d.pop("poNumber", UNSET))


        def _parse_cost_centre(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_centre = _parse_cost_centre(d.pop("costCentre", UNSET))


        invoice_service = cls(
            service_type=service_type,
            service_ref=service_ref,
            end_user=end_user,
            product=product,
            invoice_group_id=invoice_group_id,
            invoice_group=invoice_group,
            invoice_label=invoice_label,
            po_number=po_number,
            cost_centre=cost_centre,
        )


        invoice_service.additional_properties = d
        return invoice_service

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
