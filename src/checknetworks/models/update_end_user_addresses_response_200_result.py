from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_end_user_addresses_response_200_result_ipnd import check_update_end_user_addresses_response_200_result_ipnd
from ..models.update_end_user_addresses_response_200_result_ipnd import UpdateEndUserAddressesResponse200ResultIpnd
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="UpdateEndUserAddressesResponse200Result")



@_attrs_define
class UpdateEndUserAddressesResponse200Result:
    """ 
        Attributes:
            end_user (str):
            ipnd (UpdateEndUserAddressesResponse200ResultIpnd):
            contacts_masked (bool): True when the addresses below are withheld by a family violence safety record.
            service_address (EndUserAddress | None | Unset):
            billing_same_as_service (bool | None | Unset):
            billing_address (EndUserAddress | None | Unset):
     """

    end_user: str
    ipnd: UpdateEndUserAddressesResponse200ResultIpnd
    contacts_masked: bool
    service_address: EndUserAddress | None | Unset = UNSET
    billing_same_as_service: bool | None | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        end_user = self.end_user

        ipnd: str = self.ipnd

        contacts_masked = self.contacts_masked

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "ipnd": ipnd,
            "contactsMasked": contacts_masked,
        })
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
        if billing_same_as_service is not UNSET:
            field_dict["billingSameAsService"] = billing_same_as_service
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        end_user = d.pop("endUser")

        ipnd = check_update_end_user_addresses_response_200_result_ipnd(d.pop("ipnd"))




        contacts_masked = d.pop("contactsMasked")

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


        update_end_user_addresses_response_200_result = cls(
            end_user=end_user,
            ipnd=ipnd,
            contacts_masked=contacts_masked,
            service_address=service_address,
            billing_same_as_service=billing_same_as_service,
            billing_address=billing_address,
        )


        update_end_user_addresses_response_200_result.additional_properties = d
        return update_end_user_addresses_response_200_result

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
