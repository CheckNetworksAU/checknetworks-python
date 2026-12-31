from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress
  from ..models.update_end_user_addresses_body_service_address_type_0 import UpdateEndUserAddressesBodyServiceAddressType0





T = TypeVar("T", bound="UpdateEndUserAddressesBody")



@_attrs_define
class UpdateEndUserAddressesBody:
    """ Send at least one of the address fields. A field you leave out stays as it is.

        Attributes:
            service_address (None | Unset | UpdateEndUserAddressesBodyServiceAddressType0):
            billing_same_as_service (bool | Unset): True to send bills to the service address.
            billing_address (EndUserAddress | None | Unset): The billing address. Null is the service address.
            out_of_area_acknowledged (bool | Unset): `true` confirms that the end user has been given the out of area notice
                in writing and understands it. Needed when the service address changes and the new one is outside the area of an
                Australian geographic number they hold, or we could not place it. Without it the change is a 422 on this field,
                with the notice in the message, and nothing is saved. Numbers you ported in never need it. Default: False.
     """

    service_address: None | Unset | UpdateEndUserAddressesBodyServiceAddressType0 = UNSET
    billing_same_as_service: bool | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    out_of_area_acknowledged: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        from ..models.update_end_user_addresses_body_service_address_type_0 import UpdateEndUserAddressesBodyServiceAddressType0 # noqa: PLC0415
        service_address: dict[str, Any] | None | Unset
        if isinstance(self.service_address, Unset):
            service_address = UNSET
        elif isinstance(self.service_address, UpdateEndUserAddressesBodyServiceAddressType0):
            service_address = self.service_address.to_dict()
        else:
            service_address = self.service_address

        billing_same_as_service = self.billing_same_as_service

        billing_address: dict[str, Any] | None | Unset
        if isinstance(self.billing_address, Unset):
            billing_address = UNSET
        elif isinstance(self.billing_address, EndUserAddress):
            billing_address = self.billing_address.to_dict()
        else:
            billing_address = self.billing_address

        out_of_area_acknowledged = self.out_of_area_acknowledged


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_same_as_service is not UNSET:
            field_dict["billingSameAsService"] = billing_same_as_service
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        from ..models.update_end_user_addresses_body_service_address_type_0 import UpdateEndUserAddressesBodyServiceAddressType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_service_address(data: object) -> None | Unset | UpdateEndUserAddressesBodyServiceAddressType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_address_type_0 = UpdateEndUserAddressesBodyServiceAddressType0.from_dict(data)



                return service_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateEndUserAddressesBodyServiceAddressType0, data)

        service_address = _parse_service_address(d.pop("serviceAddress", UNSET))


        billing_same_as_service = d.pop("billingSameAsService", UNSET)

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


        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        update_end_user_addresses_body = cls(
            service_address=service_address,
            billing_same_as_service=billing_same_as_service,
            billing_address=billing_address,
            out_of_area_acknowledged=out_of_area_acknowledged,
        )


        update_end_user_addresses_body.additional_properties = d
        return update_end_user_addresses_body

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
