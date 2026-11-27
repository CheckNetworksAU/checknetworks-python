from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.contact import Contact
  from ..models.delivery_address import DeliveryAddress





T = TypeVar("T", bound="DispatchDetails")



@_attrs_define
class DispatchDetails:
    """ 
        Attributes:
            authority_to_leave (bool | Unset): Authority to leave parcel if no-one is home
            delivery_instructions (str | Unset):
            delivery_contact (Contact | Unset):
            delivery_to_address (DeliveryAddress | Unset):
            tracking_id (str | Unset): A tracking ID issued by Australia Post if they accept the delivery request
            delivery_status (str | Unset):
            latest_event_date (str | Unset):
     """

    authority_to_leave: bool | Unset = UNSET
    delivery_instructions: str | Unset = UNSET
    delivery_contact: Contact | Unset = UNSET
    delivery_to_address: DeliveryAddress | Unset = UNSET
    tracking_id: str | Unset = UNSET
    delivery_status: str | Unset = UNSET
    latest_event_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.contact import Contact # noqa: PLC0415
        from ..models.delivery_address import DeliveryAddress # noqa: PLC0415
        authority_to_leave = self.authority_to_leave

        delivery_instructions = self.delivery_instructions

        delivery_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delivery_contact, Unset):
            delivery_contact = self.delivery_contact.to_dict()

        delivery_to_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delivery_to_address, Unset):
            delivery_to_address = self.delivery_to_address.to_dict()

        tracking_id = self.tracking_id

        delivery_status = self.delivery_status

        latest_event_date = self.latest_event_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if authority_to_leave is not UNSET:
            field_dict["authorityToLeave"] = authority_to_leave
        if delivery_instructions is not UNSET:
            field_dict["deliveryInstructions"] = delivery_instructions
        if delivery_contact is not UNSET:
            field_dict["deliveryContact"] = delivery_contact
        if delivery_to_address is not UNSET:
            field_dict["deliveryToAddress"] = delivery_to_address
        if tracking_id is not UNSET:
            field_dict["trackingId"] = tracking_id
        if delivery_status is not UNSET:
            field_dict["deliveryStatus"] = delivery_status
        if latest_event_date is not UNSET:
            field_dict["latestEventDate"] = latest_event_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact import Contact # noqa: PLC0415
        from ..models.delivery_address import DeliveryAddress # noqa: PLC0415
        d = dict(src_dict)
        authority_to_leave = d.pop("authorityToLeave", UNSET)

        delivery_instructions = d.pop("deliveryInstructions", UNSET)

        _delivery_contact = d.pop("deliveryContact", UNSET)
        delivery_contact: Contact | Unset
        if isinstance(_delivery_contact,  Unset):
            delivery_contact = UNSET
        else:
            delivery_contact = Contact.from_dict(_delivery_contact)




        _delivery_to_address = d.pop("deliveryToAddress", UNSET)
        delivery_to_address: DeliveryAddress | Unset
        if isinstance(_delivery_to_address,  Unset):
            delivery_to_address = UNSET
        else:
            delivery_to_address = DeliveryAddress.from_dict(_delivery_to_address)




        tracking_id = d.pop("trackingId", UNSET)

        delivery_status = d.pop("deliveryStatus", UNSET)

        latest_event_date = d.pop("latestEventDate", UNSET)

        dispatch_details = cls(
            authority_to_leave=authority_to_leave,
            delivery_instructions=delivery_instructions,
            delivery_contact=delivery_contact,
            delivery_to_address=delivery_to_address,
            tracking_id=tracking_id,
            delivery_status=delivery_status,
            latest_event_date=latest_event_date,
        )


        dispatch_details.additional_properties = d
        return dispatch_details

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
