from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_account_billing_details_body_billing_address_state_type_1 import check_patch_account_billing_details_body_billing_address_state_type_1
from ..models.patch_account_billing_details_body_billing_address_state_type_1 import PatchAccountBillingDetailsBodyBillingAddressStateType1
from ..models.patch_account_billing_details_body_billing_address_state_type_2_type_1 import check_patch_account_billing_details_body_billing_address_state_type_2_type_1
from ..models.patch_account_billing_details_body_billing_address_state_type_2_type_1 import PatchAccountBillingDetailsBodyBillingAddressStateType2Type1
from ..models.patch_account_billing_details_body_billing_address_state_type_3_type_1 import check_patch_account_billing_details_body_billing_address_state_type_3_type_1
from ..models.patch_account_billing_details_body_billing_address_state_type_3_type_1 import PatchAccountBillingDetailsBodyBillingAddressStateType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PatchAccountBillingDetailsBodyBillingAddress")



@_attrs_define
class PatchAccountBillingDetailsBodyBillingAddress:
    """ 
        Attributes:
            address1 (None | str | Unset):
            address2 (None | str | Unset):
            address3 (None | str | Unset):
            locality (None | str | Unset):
            state (None | PatchAccountBillingDetailsBodyBillingAddressStateType1 |
                PatchAccountBillingDetailsBodyBillingAddressStateType2Type1 |
                PatchAccountBillingDetailsBodyBillingAddressStateType3Type1 | Unset):
            postcode (None | str | Unset):
            country (None | str | Unset): If you leave it blank, we save the address as in Australia.
     """

    address1: None | str | Unset = UNSET
    address2: None | str | Unset = UNSET
    address3: None | str | Unset = UNSET
    locality: None | str | Unset = UNSET
    state: None | PatchAccountBillingDetailsBodyBillingAddressStateType1 | PatchAccountBillingDetailsBodyBillingAddressStateType2Type1 | PatchAccountBillingDetailsBodyBillingAddressStateType3Type1 | Unset = UNSET
    postcode: None | str | Unset = UNSET
    country: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        address1: None | str | Unset
        if isinstance(self.address1, Unset):
            address1 = UNSET
        else:
            address1 = self.address1

        address2: None | str | Unset
        if isinstance(self.address2, Unset):
            address2 = UNSET
        else:
            address2 = self.address2

        address3: None | str | Unset
        if isinstance(self.address3, Unset):
            address3 = UNSET
        else:
            address3 = self.address3

        locality: None | str | Unset
        if isinstance(self.locality, Unset):
            locality = UNSET
        else:
            locality = self.locality

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

        postcode: None | str | Unset
        if isinstance(self.postcode, Unset):
            postcode = UNSET
        else:
            postcode = self.postcode

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if address3 is not UNSET:
            field_dict["address3"] = address3
        if locality is not UNSET:
            field_dict["locality"] = locality
        if state is not UNSET:
            field_dict["state"] = state
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_address1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address1 = _parse_address1(d.pop("address1", UNSET))


        def _parse_address2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address2 = _parse_address2(d.pop("address2", UNSET))


        def _parse_address3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address3 = _parse_address3(d.pop("address3", UNSET))


        def _parse_locality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locality = _parse_locality(d.pop("locality", UNSET))


        def _parse_state(data: object) -> None | PatchAccountBillingDetailsBodyBillingAddressStateType1 | PatchAccountBillingDetailsBodyBillingAddressStateType2Type1 | PatchAccountBillingDetailsBodyBillingAddressStateType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = check_patch_account_billing_details_body_billing_address_state_type_1(data)



                return state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = check_patch_account_billing_details_body_billing_address_state_type_2_type_1(data)



                return state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = check_patch_account_billing_details_body_billing_address_state_type_3_type_1(data)



                return state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PatchAccountBillingDetailsBodyBillingAddressStateType1 | PatchAccountBillingDetailsBodyBillingAddressStateType2Type1 | PatchAccountBillingDetailsBodyBillingAddressStateType3Type1 | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        def _parse_postcode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postcode = _parse_postcode(d.pop("postcode", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        patch_account_billing_details_body_billing_address = cls(
            address1=address1,
            address2=address2,
            address3=address3,
            locality=locality,
            state=state,
            postcode=postcode,
            country=country,
        )

        return patch_account_billing_details_body_billing_address

