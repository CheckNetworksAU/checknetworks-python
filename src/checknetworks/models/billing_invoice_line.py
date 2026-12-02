from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_invoice_line_charge_type_type_1 import BillingInvoiceLineChargeTypeType1
from ..models.billing_invoice_line_charge_type_type_1 import check_billing_invoice_line_charge_type_type_1
from ..models.billing_invoice_line_charge_type_type_2_type_1 import BillingInvoiceLineChargeTypeType2Type1
from ..models.billing_invoice_line_charge_type_type_2_type_1 import check_billing_invoice_line_charge_type_type_2_type_1
from ..models.billing_invoice_line_charge_type_type_3_type_1 import BillingInvoiceLineChargeTypeType3Type1
from ..models.billing_invoice_line_charge_type_type_3_type_1 import check_billing_invoice_line_charge_type_type_3_type_1
from ..models.billing_invoice_line_service_type_type_1 import BillingInvoiceLineServiceTypeType1
from ..models.billing_invoice_line_service_type_type_1 import check_billing_invoice_line_service_type_type_1
from ..models.billing_invoice_line_service_type_type_2_type_1 import BillingInvoiceLineServiceTypeType2Type1
from ..models.billing_invoice_line_service_type_type_2_type_1 import check_billing_invoice_line_service_type_type_2_type_1
from ..models.billing_invoice_line_service_type_type_3_type_1 import BillingInvoiceLineServiceTypeType3Type1
from ..models.billing_invoice_line_service_type_type_3_type_1 import check_billing_invoice_line_service_type_type_3_type_1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.billing_line_detail_row import BillingLineDetailRow





T = TypeVar("T", bound="BillingInvoiceLine")



@_attrs_define
class BillingInvoiceLine:
    """ One line of an invoice: what it charges, the service, end user and period it bills, and the rows behind it.

        Attributes:
            id (UUID | Unset): The line's public id, for its detail route and a dispute's `lineId`.
            description (str | Unset):  Example: NBN 100/20 — January 2024.
            product (None | str | Unset): The product the line charges for, as the invoice names it. Example: NBN 100/20.
            quantity (int | Unset):
            unit_price (str | Unset): The unit price without GST, to up to 5 decimal places. Deprecated. Read
                `unitPriceExGst`. Example: 49.95.
            unit_price_ex_gst (str | Unset): The unit price without GST, to up to 5 decimal places. Example: 49.95.
            unit_price_gst (str | Unset): The GST on one unit. `0.00` on a GST-free line. Example: 4.995.
            unit_price_inc_gst (str | Unset): The unit price with GST. Example: 54.945.
            total (str | Unset): The line total with GST. Deprecated. Read `totalIncGst`. Example: 54.95.
            tax (str | Unset): The GST on the line. Deprecated. Read `totalGst`. Example: 5.00.
            total_ex_gst (str | Unset): The line total without GST. Example: 49.95.
            total_gst (str | Unset): The GST on the line, as the invoice charged it. Example: 5.00.
            total_inc_gst (str | Unset): The line total with GST. Lines add up to the invoice's `totalIncGst`. Example:
                54.95.
            currency (str | Unset):  Example: AUD.
            service_type (BillingInvoiceLineServiceTypeType1 | BillingInvoiceLineServiceTypeType2Type1 |
                BillingInvoiceLineServiceTypeType3Type1 | None | Unset): The kind of service the line bills. Null for an
                account-level line or a service the API does not read. New values may be added.
            service_ref (None | str | Unset): The service, named as its own routes name it. For a data service that is the
                `{ref}` in `GET /data/services/{ref}`. For a trunk or a residential line it is the SIP username. For a fax plan,
                VPN user, VPN group or colocation service it is the id. For a transit service it is the number. For a number it
                is the number, and for a port the port's reference. Null for an account-level line. Example: AVC000123456789.
            service_category (None | str | Unset): The broad category the line bills under.
            end_user (None | str | Unset): The end user's number when the service belongs to one of your end users. Example:
                E-100045.
            group (None | str | Unset): The section of the invoice the line prints under. Example: voice.
            invoice_group (None | str | Unset): The name of the invoice group you placed the line's service in, as it stood
                when we built the invoice. Null for a line in no group. That line prints under Other. Example: Brisbane office.
            invoice_group_id (None | Unset | UUID): The invoice group's public id, as `GET /account/invoice-groups` names
                it. Null once the group has been removed. Example: 8d3f1a62-4c9e-4b07-a2d5-6e1b9c7f3a48.
            invoice_label (None | str | Unset): The service's own billing label when the invoice was built. Example: Level 3
                reception.
            po_number (None | str | Unset): The purchase order number in effect for the line. It is the service's own, or
                else its group's. Example: PO-4471.
            cost_centre (None | str | Unset): The cost centre in effect for the line. It is the service's own, or else its
                group's. Example: CC-210.
            period_start (datetime.date | None | Unset): The first day the line bills for. Null for a one-off charge.
            period_end (datetime.date | None | Unset): The last day the line bills for.
            detail (list[BillingLineDetailRow] | Unset): The rows behind the line, as the portal opens them. For a usage
                line these are the calls it charges. For a transit burst line it is the burst settlement. At most 50 come here.
                `detailHref` pages the rest.
            detail_total (int | Unset): How many rows are behind the line in all.
            detail_href (None | str | Unset): Where to page every row when there are more than `detail` carries. Null
                otherwise.
            charge_type (BillingInvoiceLineChargeTypeType1 | BillingInvoiceLineChargeTypeType2Type1 |
                BillingInvoiceLineChargeTypeType3Type1 | None | Unset): For a line that bills a one-off charge, the charge's
                `type`, as `GET /account/charges` gives it. Null for a line that bills a period, usage or a promotion's saving.
            charge_id (None | Unset | UUID): For a line that bills a one-off charge, the charge's `id`, the same as `GET
                /account/charges` and `charge.raised` gave before it was invoiced.
            external_ref (None | str | Unset): The reference you set on the line's service, if any.
     """

    id: UUID | Unset = UNSET
    description: str | Unset = UNSET
    product: None | str | Unset = UNSET
    quantity: int | Unset = UNSET
    unit_price: str | Unset = UNSET
    unit_price_ex_gst: str | Unset = UNSET
    unit_price_gst: str | Unset = UNSET
    unit_price_inc_gst: str | Unset = UNSET
    total: str | Unset = UNSET
    tax: str | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    service_type: BillingInvoiceLineServiceTypeType1 | BillingInvoiceLineServiceTypeType2Type1 | BillingInvoiceLineServiceTypeType3Type1 | None | Unset = UNSET
    service_ref: None | str | Unset = UNSET
    service_category: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    group: None | str | Unset = UNSET
    invoice_group: None | str | Unset = UNSET
    invoice_group_id: None | Unset | UUID = UNSET
    invoice_label: None | str | Unset = UNSET
    po_number: None | str | Unset = UNSET
    cost_centre: None | str | Unset = UNSET
    period_start: datetime.date | None | Unset = UNSET
    period_end: datetime.date | None | Unset = UNSET
    detail: list[BillingLineDetailRow] | Unset = UNSET
    detail_total: int | Unset = UNSET
    detail_href: None | str | Unset = UNSET
    charge_type: BillingInvoiceLineChargeTypeType1 | BillingInvoiceLineChargeTypeType2Type1 | BillingInvoiceLineChargeTypeType3Type1 | None | Unset = UNSET
    charge_id: None | Unset | UUID = UNSET
    external_ref: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_line_detail_row import BillingLineDetailRow # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        description = self.description

        product: None | str | Unset
        if isinstance(self.product, Unset):
            product = UNSET
        else:
            product = self.product

        quantity = self.quantity

        unit_price = self.unit_price

        unit_price_ex_gst = self.unit_price_ex_gst

        unit_price_gst = self.unit_price_gst

        unit_price_inc_gst = self.unit_price_inc_gst

        total = self.total

        tax = self.tax

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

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

        service_category: None | str | Unset
        if isinstance(self.service_category, Unset):
            service_category = UNSET
        else:
            service_category = self.service_category

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        invoice_group: None | str | Unset
        if isinstance(self.invoice_group, Unset):
            invoice_group = UNSET
        else:
            invoice_group = self.invoice_group

        invoice_group_id: None | str | Unset
        if isinstance(self.invoice_group_id, Unset):
            invoice_group_id = UNSET
        elif isinstance(self.invoice_group_id, UUID):
            invoice_group_id = str(self.invoice_group_id)
        else:
            invoice_group_id = self.invoice_group_id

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

        period_start: None | str | Unset
        if isinstance(self.period_start, Unset):
            period_start = UNSET
        elif isinstance(self.period_start, datetime.date):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str | Unset
        if isinstance(self.period_end, Unset):
            period_end = UNSET
        elif isinstance(self.period_end, datetime.date):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

        detail: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.detail, Unset):
            detail = []
            for detail_item_data in self.detail:
                detail_item = detail_item_data.to_dict()
                detail.append(detail_item)



        detail_total = self.detail_total

        detail_href: None | str | Unset
        if isinstance(self.detail_href, Unset):
            detail_href = UNSET
        else:
            detail_href = self.detail_href

        charge_type: None | str | Unset
        if isinstance(self.charge_type, Unset):
            charge_type = UNSET
        elif isinstance(self.charge_type, str):
            charge_type = self.charge_type
        elif isinstance(self.charge_type, str):
            charge_type = self.charge_type
        elif isinstance(self.charge_type, str):
            charge_type = self.charge_type
        else:
            charge_type = self.charge_type

        charge_id: None | str | Unset
        if isinstance(self.charge_id, Unset):
            charge_id = UNSET
        elif isinstance(self.charge_id, UUID):
            charge_id = str(self.charge_id)
        else:
            charge_id = self.charge_id

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if product is not UNSET:
            field_dict["product"] = product
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if unit_price_ex_gst is not UNSET:
            field_dict["unitPriceExGst"] = unit_price_ex_gst
        if unit_price_gst is not UNSET:
            field_dict["unitPriceGst"] = unit_price_gst
        if unit_price_inc_gst is not UNSET:
            field_dict["unitPriceIncGst"] = unit_price_inc_gst
        if total is not UNSET:
            field_dict["total"] = total
        if tax is not UNSET:
            field_dict["tax"] = tax
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if service_category is not UNSET:
            field_dict["serviceCategory"] = service_category
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if group is not UNSET:
            field_dict["group"] = group
        if invoice_group is not UNSET:
            field_dict["invoiceGroup"] = invoice_group
        if invoice_group_id is not UNSET:
            field_dict["invoiceGroupId"] = invoice_group_id
        if invoice_label is not UNSET:
            field_dict["invoiceLabel"] = invoice_label
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if cost_centre is not UNSET:
            field_dict["costCentre"] = cost_centre
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if detail is not UNSET:
            field_dict["detail"] = detail
        if detail_total is not UNSET:
            field_dict["detailTotal"] = detail_total
        if detail_href is not UNSET:
            field_dict["detailHref"] = detail_href
        if charge_type is not UNSET:
            field_dict["chargeType"] = charge_type
        if charge_id is not UNSET:
            field_dict["chargeId"] = charge_id
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_line_detail_row import BillingLineDetailRow # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        description = d.pop("description", UNSET)

        def _parse_product(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product = _parse_product(d.pop("product", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        unit_price_ex_gst = d.pop("unitPriceExGst", UNSET)

        unit_price_gst = d.pop("unitPriceGst", UNSET)

        unit_price_inc_gst = d.pop("unitPriceIncGst", UNSET)

        total = d.pop("total", UNSET)

        tax = d.pop("tax", UNSET)

        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_service_type(data: object) -> BillingInvoiceLineServiceTypeType1 | BillingInvoiceLineServiceTypeType2Type1 | BillingInvoiceLineServiceTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_1 = check_billing_invoice_line_service_type_type_1(data)



                return service_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_2_type_1 = check_billing_invoice_line_service_type_type_2_type_1(data)



                return service_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_3_type_1 = check_billing_invoice_line_service_type_type_3_type_1(data)



                return service_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BillingInvoiceLineServiceTypeType1 | BillingInvoiceLineServiceTypeType2Type1 | BillingInvoiceLineServiceTypeType3Type1 | None | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


        def _parse_service_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_ref = _parse_service_ref(d.pop("serviceRef", UNSET))


        def _parse_service_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_category = _parse_service_category(d.pop("serviceCategory", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        def _parse_invoice_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_group = _parse_invoice_group(d.pop("invoiceGroup", UNSET))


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


        def _parse_period_start(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.date.fromisoformat(data)



                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_start = _parse_period_start(d.pop("periodStart", UNSET))


        def _parse_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.date.fromisoformat(data)



                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_end = _parse_period_end(d.pop("periodEnd", UNSET))


        _detail = d.pop("detail", UNSET)
        detail: list[BillingLineDetailRow] | Unset = UNSET
        if _detail is not UNSET:
            detail = []
            for detail_item_data in _detail:
                detail_item = BillingLineDetailRow.from_dict(detail_item_data)



                detail.append(detail_item)


        detail_total = d.pop("detailTotal", UNSET)

        def _parse_detail_href(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_href = _parse_detail_href(d.pop("detailHref", UNSET))


        def _parse_charge_type(data: object) -> BillingInvoiceLineChargeTypeType1 | BillingInvoiceLineChargeTypeType2Type1 | BillingInvoiceLineChargeTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_type_type_1 = check_billing_invoice_line_charge_type_type_1(data)



                return charge_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_type_type_2_type_1 = check_billing_invoice_line_charge_type_type_2_type_1(data)



                return charge_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_type_type_3_type_1 = check_billing_invoice_line_charge_type_type_3_type_1(data)



                return charge_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BillingInvoiceLineChargeTypeType1 | BillingInvoiceLineChargeTypeType2Type1 | BillingInvoiceLineChargeTypeType3Type1 | None | Unset, data)

        charge_type = _parse_charge_type(d.pop("chargeType", UNSET))


        def _parse_charge_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_id_type_0 = UUID(data)



                return charge_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        charge_id = _parse_charge_id(d.pop("chargeId", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        billing_invoice_line = cls(
            id=id,
            description=description,
            product=product,
            quantity=quantity,
            unit_price=unit_price,
            unit_price_ex_gst=unit_price_ex_gst,
            unit_price_gst=unit_price_gst,
            unit_price_inc_gst=unit_price_inc_gst,
            total=total,
            tax=tax,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            service_type=service_type,
            service_ref=service_ref,
            service_category=service_category,
            end_user=end_user,
            group=group,
            invoice_group=invoice_group,
            invoice_group_id=invoice_group_id,
            invoice_label=invoice_label,
            po_number=po_number,
            cost_centre=cost_centre,
            period_start=period_start,
            period_end=period_end,
            detail=detail,
            detail_total=detail_total,
            detail_href=detail_href,
            charge_type=charge_type,
            charge_id=charge_id,
            external_ref=external_ref,
        )


        billing_invoice_line.additional_properties = d
        return billing_invoice_line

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
