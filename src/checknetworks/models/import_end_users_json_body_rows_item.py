from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_end_users_json_body_rows_item_type import check_import_end_users_json_body_rows_item_type
from ..models.import_end_users_json_body_rows_item_type import ImportEndUsersJsonBodyRowsItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ImportEndUsersJsonBodyRowsItem")



@_attrs_define
class ImportEndUsersJsonBodyRowsItem:
    """ 
        Attributes:
            type_ (ImportEndUsersJsonBodyRowsItemType | Unset):  Default: 'residential'.
            salutation (str | Unset): One of Mr, Mrs, Ms, Miss, Mx or Dr.
            first_name (str | Unset): The same as `first_name`, in the API's own case.
            last_name (str | Unset): The same as `last_name`, in the API's own case.
            name (str | Unset): The full name, in place of a first and last name. We split it at its last space.
            abn (str | Unset): An ABN, checked with the ATO check digit. Spaces are allowed. Kept for a business only.
            trading_name (str | Unset): The same as `trading_name`, in the API's own case.
            entity_type (str | Unset): The same as `entity_type`, in the API's own case.
            billing_contact_salutation (str | Unset): The same as `billing_contact_salutation`, in the API's own case.
            billing_contact_first_name (str | Unset): The same as `billing_contact_first_name`, in the API's own case.
            billing_contact_last_name (str | Unset): The same as `billing_contact_last_name`, in the API's own case.
            billing_email (str | Unset): The same as `billing_email`, in the API's own case.
            billing_contact_phone (str | Unset): The same as `billing_contact_phone`, in the API's own case.
            billing_address_1 (str | Unset): The same as `billing_address_1`, in the API's own case.
            billing_address_2 (str | Unset): The same as `billing_address_2`, in the API's own case.
            billing_suburb (str | Unset): The same as `billing_suburb`, in the API's own case.
            billing_state (str | Unset): The same as `billing_state`, in the API's own case.
            billing_postcode (str | Unset): The same as `billing_postcode`, in the API's own case.
            business_name (str | Unset): The same as `business_name`, in the API's own case.
            email (str | Unset):
            phone (str | Unset):
            external_ref (str | Unset): The same as `external_ref`, in the API's own case.
            invite (bool | Unset): Send a login invite to `email`, which is then required.
     """

    type_: ImportEndUsersJsonBodyRowsItemType | Unset = 'residential'
    salutation: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    name: str | Unset = UNSET
    abn: str | Unset = UNSET
    trading_name: str | Unset = UNSET
    entity_type: str | Unset = UNSET
    billing_contact_salutation: str | Unset = UNSET
    billing_contact_first_name: str | Unset = UNSET
    billing_contact_last_name: str | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_contact_phone: str | Unset = UNSET
    billing_address_1: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_suburb: str | Unset = UNSET
    billing_state: str | Unset = UNSET
    billing_postcode: str | Unset = UNSET
    business_name: str | Unset = UNSET
    email: str | Unset = UNSET
    phone: str | Unset = UNSET
    external_ref: str | Unset = UNSET
    invite: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        salutation = self.salutation

        first_name = self.first_name

        last_name = self.last_name

        name = self.name

        abn = self.abn

        trading_name = self.trading_name

        entity_type = self.entity_type

        billing_contact_salutation = self.billing_contact_salutation

        billing_contact_first_name = self.billing_contact_first_name

        billing_contact_last_name = self.billing_contact_last_name

        billing_email = self.billing_email

        billing_contact_phone = self.billing_contact_phone

        billing_address_1 = self.billing_address_1

        billing_address_2 = self.billing_address_2

        billing_suburb = self.billing_suburb

        billing_state = self.billing_state

        billing_postcode = self.billing_postcode

        business_name = self.business_name

        email = self.email

        phone = self.phone

        external_ref = self.external_ref

        invite = self.invite


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if salutation is not UNSET:
            field_dict["salutation"] = salutation
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if name is not UNSET:
            field_dict["name"] = name
        if abn is not UNSET:
            field_dict["abn"] = abn
        if trading_name is not UNSET:
            field_dict["tradingName"] = trading_name
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type
        if billing_contact_salutation is not UNSET:
            field_dict["billingContactSalutation"] = billing_contact_salutation
        if billing_contact_first_name is not UNSET:
            field_dict["billingContactFirstName"] = billing_contact_first_name
        if billing_contact_last_name is not UNSET:
            field_dict["billingContactLastName"] = billing_contact_last_name
        if billing_email is not UNSET:
            field_dict["billingEmail"] = billing_email
        if billing_contact_phone is not UNSET:
            field_dict["billingContactPhone"] = billing_contact_phone
        if billing_address_1 is not UNSET:
            field_dict["billingAddress1"] = billing_address_1
        if billing_address_2 is not UNSET:
            field_dict["billingAddress2"] = billing_address_2
        if billing_suburb is not UNSET:
            field_dict["billingSuburb"] = billing_suburb
        if billing_state is not UNSET:
            field_dict["billingState"] = billing_state
        if billing_postcode is not UNSET:
            field_dict["billingPostcode"] = billing_postcode
        if business_name is not UNSET:
            field_dict["businessName"] = business_name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if invite is not UNSET:
            field_dict["invite"] = invite

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: ImportEndUsersJsonBodyRowsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_import_end_users_json_body_rows_item_type(_type_)




        salutation = d.pop("salutation", UNSET)

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        name = d.pop("name", UNSET)

        abn = d.pop("abn", UNSET)

        trading_name = d.pop("tradingName", UNSET)

        entity_type = d.pop("entityType", UNSET)

        billing_contact_salutation = d.pop("billingContactSalutation", UNSET)

        billing_contact_first_name = d.pop("billingContactFirstName", UNSET)

        billing_contact_last_name = d.pop("billingContactLastName", UNSET)

        billing_email = d.pop("billingEmail", UNSET)

        billing_contact_phone = d.pop("billingContactPhone", UNSET)

        billing_address_1 = d.pop("billingAddress1", UNSET)

        billing_address_2 = d.pop("billingAddress2", UNSET)

        billing_suburb = d.pop("billingSuburb", UNSET)

        billing_state = d.pop("billingState", UNSET)

        billing_postcode = d.pop("billingPostcode", UNSET)

        business_name = d.pop("businessName", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        external_ref = d.pop("externalRef", UNSET)

        invite = d.pop("invite", UNSET)

        import_end_users_json_body_rows_item = cls(
            type_=type_,
            salutation=salutation,
            first_name=first_name,
            last_name=last_name,
            name=name,
            abn=abn,
            trading_name=trading_name,
            entity_type=entity_type,
            billing_contact_salutation=billing_contact_salutation,
            billing_contact_first_name=billing_contact_first_name,
            billing_contact_last_name=billing_contact_last_name,
            billing_email=billing_email,
            billing_contact_phone=billing_contact_phone,
            billing_address_1=billing_address_1,
            billing_address_2=billing_address_2,
            billing_suburb=billing_suburb,
            billing_state=billing_state,
            billing_postcode=billing_postcode,
            business_name=business_name,
            email=email,
            phone=phone,
            external_ref=external_ref,
            invite=invite,
        )


        import_end_users_json_body_rows_item.additional_properties = d
        return import_end_users_json_body_rows_item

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
