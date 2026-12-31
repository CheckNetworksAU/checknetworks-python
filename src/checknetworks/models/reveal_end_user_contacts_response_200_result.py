from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_1 import check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_1
from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_1 import RevealEndUserContactsResponse200ResultAltContactSalutationType1
from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_2_type_1 import check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_2_type_1
from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_2_type_1 import RevealEndUserContactsResponse200ResultAltContactSalutationType2Type1
from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_3_type_1 import check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_3_type_1
from ..models.reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_3_type_1 import RevealEndUserContactsResponse200ResultAltContactSalutationType3Type1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_1 import check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_1 import RevealEndUserContactsResponse200ResultBillingContactSalutationType1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_2_type_1 import check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_2_type_1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_2_type_1 import RevealEndUserContactsResponse200ResultBillingContactSalutationType2Type1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_3_type_1 import check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_3_type_1
from ..models.reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_3_type_1 import RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="RevealEndUserContactsResponse200Result")



@_attrs_define
class RevealEndUserContactsResponse200Result:
    """ 
        Attributes:
            end_user (str):
            contacts_masked (bool): Whether other reads mask these.
            email (None | str | Unset):
            phone (None | str | Unset):
            alt_contact_name (None | str | Unset):
            alt_contact_salutation (None | RevealEndUserContactsResponse200ResultAltContactSalutationType1 |
                RevealEndUserContactsResponse200ResultAltContactSalutationType2Type1 |
                RevealEndUserContactsResponse200ResultAltContactSalutationType3Type1 | Unset):
            alt_contact_first_name (None | str | Unset):
            alt_contact_last_name (None | str | Unset):
            alt_contact_email (None | str | Unset):
            alt_contact_phone (None | str | Unset):
            billing_contact_name (None | str | Unset):
            billing_contact_salutation (None | RevealEndUserContactsResponse200ResultBillingContactSalutationType1 |
                RevealEndUserContactsResponse200ResultBillingContactSalutationType2Type1 |
                RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1 | Unset):
            billing_contact_first_name (None | str | Unset):
            billing_contact_last_name (None | str | Unset):
            billing_contact_phone (None | str | Unset):
            billing_email (None | str | Unset):
            service_address (EndUserAddress | None | Unset):
            billing_same_as_service (bool | Unset):
            billing_address (EndUserAddress | None | Unset):
     """

    end_user: str
    contacts_masked: bool
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    alt_contact_name: None | str | Unset = UNSET
    alt_contact_salutation: None | RevealEndUserContactsResponse200ResultAltContactSalutationType1 | RevealEndUserContactsResponse200ResultAltContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultAltContactSalutationType3Type1 | Unset = UNSET
    alt_contact_first_name: None | str | Unset = UNSET
    alt_contact_last_name: None | str | Unset = UNSET
    alt_contact_email: None | str | Unset = UNSET
    alt_contact_phone: None | str | Unset = UNSET
    billing_contact_name: None | str | Unset = UNSET
    billing_contact_salutation: None | RevealEndUserContactsResponse200ResultBillingContactSalutationType1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1 | Unset = UNSET
    billing_contact_first_name: None | str | Unset = UNSET
    billing_contact_last_name: None | str | Unset = UNSET
    billing_contact_phone: None | str | Unset = UNSET
    billing_email: None | str | Unset = UNSET
    service_address: EndUserAddress | None | Unset = UNSET
    billing_same_as_service: bool | Unset = UNSET
    billing_address: EndUserAddress | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        end_user = self.end_user

        contacts_masked = self.contacts_masked

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        alt_contact_name: None | str | Unset
        if isinstance(self.alt_contact_name, Unset):
            alt_contact_name = UNSET
        else:
            alt_contact_name = self.alt_contact_name

        alt_contact_salutation: None | str | Unset
        if isinstance(self.alt_contact_salutation, Unset):
            alt_contact_salutation = UNSET
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        elif isinstance(self.alt_contact_salutation, str):
            alt_contact_salutation = self.alt_contact_salutation
        else:
            alt_contact_salutation = self.alt_contact_salutation

        alt_contact_first_name: None | str | Unset
        if isinstance(self.alt_contact_first_name, Unset):
            alt_contact_first_name = UNSET
        else:
            alt_contact_first_name = self.alt_contact_first_name

        alt_contact_last_name: None | str | Unset
        if isinstance(self.alt_contact_last_name, Unset):
            alt_contact_last_name = UNSET
        else:
            alt_contact_last_name = self.alt_contact_last_name

        alt_contact_email: None | str | Unset
        if isinstance(self.alt_contact_email, Unset):
            alt_contact_email = UNSET
        else:
            alt_contact_email = self.alt_contact_email

        alt_contact_phone: None | str | Unset
        if isinstance(self.alt_contact_phone, Unset):
            alt_contact_phone = UNSET
        else:
            alt_contact_phone = self.alt_contact_phone

        billing_contact_name: None | str | Unset
        if isinstance(self.billing_contact_name, Unset):
            billing_contact_name = UNSET
        else:
            billing_contact_name = self.billing_contact_name

        billing_contact_salutation: None | str | Unset
        if isinstance(self.billing_contact_salutation, Unset):
            billing_contact_salutation = UNSET
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        elif isinstance(self.billing_contact_salutation, str):
            billing_contact_salutation = self.billing_contact_salutation
        else:
            billing_contact_salutation = self.billing_contact_salutation

        billing_contact_first_name: None | str | Unset
        if isinstance(self.billing_contact_first_name, Unset):
            billing_contact_first_name = UNSET
        else:
            billing_contact_first_name = self.billing_contact_first_name

        billing_contact_last_name: None | str | Unset
        if isinstance(self.billing_contact_last_name, Unset):
            billing_contact_last_name = UNSET
        else:
            billing_contact_last_name = self.billing_contact_last_name

        billing_contact_phone: None | str | Unset
        if isinstance(self.billing_contact_phone, Unset):
            billing_contact_phone = UNSET
        else:
            billing_contact_phone = self.billing_contact_phone

        billing_email: None | str | Unset
        if isinstance(self.billing_email, Unset):
            billing_email = UNSET
        else:
            billing_email = self.billing_email

        service_address: dict[str, Any] | None | Unset
        if isinstance(self.service_address, Unset):
            service_address = UNSET
        elif isinstance(self.service_address, EndUserAddress):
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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "contactsMasked": contacts_masked,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if alt_contact_name is not UNSET:
            field_dict["altContactName"] = alt_contact_name
        if alt_contact_salutation is not UNSET:
            field_dict["altContactSalutation"] = alt_contact_salutation
        if alt_contact_first_name is not UNSET:
            field_dict["altContactFirstName"] = alt_contact_first_name
        if alt_contact_last_name is not UNSET:
            field_dict["altContactLastName"] = alt_contact_last_name
        if alt_contact_email is not UNSET:
            field_dict["altContactEmail"] = alt_contact_email
        if alt_contact_phone is not UNSET:
            field_dict["altContactPhone"] = alt_contact_phone
        if billing_contact_name is not UNSET:
            field_dict["billingContactName"] = billing_contact_name
        if billing_contact_salutation is not UNSET:
            field_dict["billingContactSalutation"] = billing_contact_salutation
        if billing_contact_first_name is not UNSET:
            field_dict["billingContactFirstName"] = billing_contact_first_name
        if billing_contact_last_name is not UNSET:
            field_dict["billingContactLastName"] = billing_contact_last_name
        if billing_contact_phone is not UNSET:
            field_dict["billingContactPhone"] = billing_contact_phone
        if billing_email is not UNSET:
            field_dict["billingEmail"] = billing_email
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

        contacts_masked = d.pop("contactsMasked")

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_alt_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_name = _parse_alt_contact_name(d.pop("altContactName", UNSET))


        def _parse_alt_contact_salutation(data: object) -> None | RevealEndUserContactsResponse200ResultAltContactSalutationType1 | RevealEndUserContactsResponse200ResultAltContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultAltContactSalutationType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_1 = check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_1(data)



                return alt_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_2_type_1 = check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_2_type_1(data)



                return alt_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                alt_contact_salutation_type_3_type_1 = check_reveal_end_user_contacts_response_200_result_alt_contact_salutation_type_3_type_1(data)



                return alt_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RevealEndUserContactsResponse200ResultAltContactSalutationType1 | RevealEndUserContactsResponse200ResultAltContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultAltContactSalutationType3Type1 | Unset, data)

        alt_contact_salutation = _parse_alt_contact_salutation(d.pop("altContactSalutation", UNSET))


        def _parse_alt_contact_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_first_name = _parse_alt_contact_first_name(d.pop("altContactFirstName", UNSET))


        def _parse_alt_contact_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_last_name = _parse_alt_contact_last_name(d.pop("altContactLastName", UNSET))


        def _parse_alt_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_email = _parse_alt_contact_email(d.pop("altContactEmail", UNSET))


        def _parse_alt_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_contact_phone = _parse_alt_contact_phone(d.pop("altContactPhone", UNSET))


        def _parse_billing_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_name = _parse_billing_contact_name(d.pop("billingContactName", UNSET))


        def _parse_billing_contact_salutation(data: object) -> None | RevealEndUserContactsResponse200ResultBillingContactSalutationType1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_1 = check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_1(data)



                return billing_contact_salutation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_2_type_1 = check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_2_type_1(data)



                return billing_contact_salutation_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_contact_salutation_type_3_type_1 = check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_3_type_1(data)



                return billing_contact_salutation_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RevealEndUserContactsResponse200ResultBillingContactSalutationType1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType2Type1 | RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1 | Unset, data)

        billing_contact_salutation = _parse_billing_contact_salutation(d.pop("billingContactSalutation", UNSET))


        def _parse_billing_contact_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_first_name = _parse_billing_contact_first_name(d.pop("billingContactFirstName", UNSET))


        def _parse_billing_contact_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_last_name = _parse_billing_contact_last_name(d.pop("billingContactLastName", UNSET))


        def _parse_billing_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_contact_phone = _parse_billing_contact_phone(d.pop("billingContactPhone", UNSET))


        def _parse_billing_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_email = _parse_billing_email(d.pop("billingEmail", UNSET))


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


        reveal_end_user_contacts_response_200_result = cls(
            end_user=end_user,
            contacts_masked=contacts_masked,
            email=email,
            phone=phone,
            alt_contact_name=alt_contact_name,
            alt_contact_salutation=alt_contact_salutation,
            alt_contact_first_name=alt_contact_first_name,
            alt_contact_last_name=alt_contact_last_name,
            alt_contact_email=alt_contact_email,
            alt_contact_phone=alt_contact_phone,
            billing_contact_name=billing_contact_name,
            billing_contact_salutation=billing_contact_salutation,
            billing_contact_first_name=billing_contact_first_name,
            billing_contact_last_name=billing_contact_last_name,
            billing_contact_phone=billing_contact_phone,
            billing_email=billing_email,
            service_address=service_address,
            billing_same_as_service=billing_same_as_service,
            billing_address=billing_address,
        )


        reveal_end_user_contacts_response_200_result.additional_properties = d
        return reveal_end_user_contacts_response_200_result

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
