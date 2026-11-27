from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_delayed_order_create_end_user_type import check_data_delayed_order_create_end_user_type
from ..models.data_delayed_order_create_end_user_type import DataDelayedOrderCreateEndUserType
from ..models.data_delayed_order_create_transfer_type import check_data_delayed_order_create_transfer_type
from ..models.data_delayed_order_create_transfer_type import DataDelayedOrderCreateTransferType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.addons_type_0_item import AddonsType0Item





T = TypeVar("T", bound="PostDataDelayedOrderBody")



@_attrs_define
class PostDataDelayedOrderBody:
    """ 
        Attributes:
            opc_id (str): The Opticomm Property ID (OPC #) for the premises the order is for. Use an
                "/opticomm/address/search" request to retrieve this for an address. Example: OPC000000016441.
            bandwidth_product_sku (str): Product SKU of the Bandwidth Product being ordered.
                Use the `productAvailability` list from an Opticomm Service Qualification request to find selectable options for
                the property (OPC #).
                 Example: Opt-WSL3-500-50.
            order_reference (str): Your Reference Number for this order. Max of 45 characters.
                Only alphabetic characters ("a-Z"), numbers ("0-9"), underscores ("_"), hyphens ("-") and periods (".") are
                allowed.
                 Example: PO-2026-04821.
            submit_timestamp (datetime.datetime): When to submit this order to the carrier. Must be at least 15 minutes into
                the future and no more than 30 days into the future.
                Must be an ISO 8601 date-time with its UTC offset, for example `2026-12-01T09:00:00+11:00` or
                `2026-11-30T22:00:00Z`. A time without an offset is refused with a 422 naming the field.
            port_id (str | Unset): (Optional) The NTD UNI-D port to deliver the service on. Use the Service Qualification
                response's `ntd.dataPorts` to find a Free port. When omitted, the first free port is selected. Example:
                1-UNI-D2.
            appointment_id (str | Unset): (Conditional) A reserved installation appointment for the property. Required when
                the Service Qualification response indicates `appointmentRequired` (typically Service Class 2 premises).
            transfer_type (DataDelayedOrderCreateTransferType | Unset): (Conditional) Set for a service-transfer (churn)
                order — taking over an active service at the property from another provider.
            customer_authority_date (datetime.datetime | Unset): (Conditional) The date Customer Authority was obtained from
                the end user. Mandatory for, and only relevant to, Service Transfer orders. Must be less than 45 days old.
            planned_completion_date (datetime.date | Unset): (Optional) The earliest date the order should complete. When
                omitted, the order completes as soon as possible.
            end_user (None | str | Unset): (Optional) The end user the service is for, by its public number. The service,
                its charges and its usage are then theirs, as an order placed in the portal for them. One of your end users that
                is not archived; any other number is a 422 and no order is placed. Example: 100042.
            end_user_type (DataDelayedOrderCreateEndUserType | Unset): (Optional) The end-user type for the service. Left
                out, it is taken from the end user's own type, as the portal does.
            addons (list[AddonsType0Item] | None | Unset): (Optional) The add-on products to sell with the service, each
                with a quantity. Only the add-ons the portal offers for the chosen plan may be sent; any other is a 422. Left
                out, the order carries the plan's default add-ons, as the portal ticks them; an empty list carries none. Each
                starts billing when the carrier accepts the order.
            priority_assist (bool | Unset): (Optional) Sent to the carrier as its priority assist flag. Defaults to false.
                "true" is accepted only for a customer on our Priority Assistance register (the `endUser`, or when none is named
                your own account or your own end user, never another end user's); otherwise the order is refused with a 422 on
                `priorityAssist` before anything is held.
     """

    opc_id: str
    bandwidth_product_sku: str
    order_reference: str
    submit_timestamp: datetime.datetime
    port_id: str | Unset = UNSET
    appointment_id: str | Unset = UNSET
    transfer_type: DataDelayedOrderCreateTransferType | Unset = UNSET
    customer_authority_date: datetime.datetime | Unset = UNSET
    planned_completion_date: datetime.date | Unset = UNSET
    end_user: None | str | Unset = UNSET
    end_user_type: DataDelayedOrderCreateEndUserType | Unset = UNSET
    addons: list[AddonsType0Item] | None | Unset = UNSET
    priority_assist: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.addons_type_0_item import AddonsType0Item # noqa: PLC0415
        opc_id = self.opc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        order_reference = self.order_reference

        submit_timestamp = self.submit_timestamp.isoformat()

        port_id = self.port_id

        appointment_id = self.appointment_id

        transfer_type: str | Unset = UNSET
        if not isinstance(self.transfer_type, Unset):
            transfer_type = self.transfer_type


        customer_authority_date: str | Unset = UNSET
        if not isinstance(self.customer_authority_date, Unset):
            customer_authority_date = self.customer_authority_date.isoformat()

        planned_completion_date: str | Unset = UNSET
        if not isinstance(self.planned_completion_date, Unset):
            planned_completion_date = self.planned_completion_date.isoformat()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        addons: list[dict[str, Any]] | None | Unset
        if isinstance(self.addons, Unset):
            addons = UNSET
        elif isinstance(self.addons, list):
            addons = []
            for componentsschemasaddons_type_0_item_data in self.addons:
                componentsschemasaddons_type_0_item = componentsschemasaddons_type_0_item_data.to_dict()
                addons.append(componentsschemasaddons_type_0_item)


        else:
            addons = self.addons

        priority_assist = self.priority_assist


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "opcId": opc_id,
            "bandwidthProductSku": bandwidth_product_sku,
            "orderReference": order_reference,
            "submitTimestamp": submit_timestamp,
        })
        if port_id is not UNSET:
            field_dict["portId"] = port_id
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if addons is not UNSET:
            field_dict["addons"] = addons
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.addons_type_0_item import AddonsType0Item # noqa: PLC0415
        d = dict(src_dict)
        opc_id = d.pop("opcId")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        order_reference = d.pop("orderReference")

        submit_timestamp = datetime.datetime.fromisoformat(d.pop("submitTimestamp"))




        port_id = d.pop("portId", UNSET)

        appointment_id = d.pop("appointmentId", UNSET)

        _transfer_type = d.pop("transferType", UNSET)
        transfer_type: DataDelayedOrderCreateTransferType | Unset
        if isinstance(_transfer_type,  Unset):
            transfer_type = UNSET
        else:
            transfer_type = check_data_delayed_order_create_transfer_type(_transfer_type)




        _customer_authority_date = d.pop("customerAuthorityDate", UNSET)
        customer_authority_date: datetime.datetime | Unset
        if isinstance(_customer_authority_date,  Unset):
            customer_authority_date = UNSET
        else:
            customer_authority_date = datetime.datetime.fromisoformat(_customer_authority_date)




        _planned_completion_date = d.pop("plannedCompletionDate", UNSET)
        planned_completion_date: datetime.date | Unset
        if isinstance(_planned_completion_date,  Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = datetime.date.fromisoformat(_planned_completion_date)




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: DataDelayedOrderCreateEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_data_delayed_order_create_end_user_type(_end_user_type)




        def _parse_addons(data: object) -> list[AddonsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemasaddons_type_0 = []
                _componentsschemasaddons_type_0 = data
                for componentsschemasaddons_type_0_item_data in (_componentsschemasaddons_type_0):
                    componentsschemasaddons_type_0_item = AddonsType0Item.from_dict(componentsschemasaddons_type_0_item_data)



                    componentsschemasaddons_type_0.append(componentsschemasaddons_type_0_item)

                return componentsschemasaddons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AddonsType0Item] | None | Unset, data)

        addons = _parse_addons(d.pop("addons", UNSET))


        priority_assist = d.pop("priorityAssist", UNSET)

        post_data_delayed_order_body = cls(
            opc_id=opc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_reference=order_reference,
            submit_timestamp=submit_timestamp,
            port_id=port_id,
            appointment_id=appointment_id,
            transfer_type=transfer_type,
            customer_authority_date=customer_authority_date,
            planned_completion_date=planned_completion_date,
            end_user=end_user,
            end_user_type=end_user_type,
            addons=addons,
            priority_assist=priority_assist,
        )


        post_data_delayed_order_body.additional_properties = d
        return post_data_delayed_order_body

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
