from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_account_response_200_result_status import check_get_account_response_200_result_status
from ..models.get_account_response_200_result_status import GetAccountResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_billing_address import AccountBillingAddress
  from ..models.account_billing_contact import AccountBillingContact
  from ..models.credit_position import CreditPosition
  from ..models.get_account_response_200_result_address import GetAccountResponse200ResultAddress
  from ..models.get_account_response_200_result_caller_scopes import GetAccountResponse200ResultCallerScopes
  from ..models.get_account_response_200_result_entity_details import GetAccountResponse200ResultEntityDetails
  from ..models.get_account_response_200_result_features import GetAccountResponse200ResultFeatures





T = TypeVar("T", bound="GetAccountResponse200Result")



@_attrs_define
class GetAccountResponse200Result:
    """ 
        Attributes:
            client_number (str | Unset): Your client number with Check Networks.
            status (GetAccountResponse200ResultStatus | Unset): Your account status.
            is_suspended (bool | Unset): True while the account is suspended. A suspended account can read but not change
                anything. Every write answers 403 with code `account_suspended` until we restore it, except `POST /end-
                users/{endUser}/safety-reversals`.
            entity_details (GetAccountResponse200ResultEntityDetails | Unset): Your legal entity details as recorded with
                Check Networks.
            address (GetAccountResponse200ResultAddress | Unset): Your primary address as we have it on file.
            billing_address (AccountBillingAddress | Unset): The address printed on our invoices to you, in the same shape
                as the account's `address`. Each line is null when not on file.
            billing_contact (AccountBillingContact | Unset): Your billing contact, where invoices and billing notices go.
                Each field is null when not on file.
            features (GetAccountResponse200ResultFeatures | Unset): What your account may order and use. You can tell from
                this whether a call would be refused. We accept an order only when its product is `true` in `orderable`,
                `orderChecksOutstanding` is empty and `ordersHeld` is false. Otherwise every order answers 403.
            caller_scopes (GetAccountResponse200ResultCallerScopes | Unset): The scopes of the token making this call, and
                the scopes its API key may ask for. A call that needs a scope outside `token` answers 403 with code
                `missing_scope`. If the scope is in `key` but not `token`, request a new token that asks for it.
            created_at (datetime.datetime | None | Unset): When the account was opened, in UTC.
            updated_at (datetime.datetime | None | Unset): When the account's details last changed, in UTC.
            billing_details (CreditPosition | Unset):
     """

    client_number: str | Unset = UNSET
    status: GetAccountResponse200ResultStatus | Unset = UNSET
    is_suspended: bool | Unset = UNSET
    entity_details: GetAccountResponse200ResultEntityDetails | Unset = UNSET
    address: GetAccountResponse200ResultAddress | Unset = UNSET
    billing_address: AccountBillingAddress | Unset = UNSET
    billing_contact: AccountBillingContact | Unset = UNSET
    features: GetAccountResponse200ResultFeatures | Unset = UNSET
    caller_scopes: GetAccountResponse200ResultCallerScopes | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    billing_details: CreditPosition | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_billing_address import AccountBillingAddress # noqa: PLC0415
        from ..models.account_billing_contact import AccountBillingContact # noqa: PLC0415
        from ..models.credit_position import CreditPosition # noqa: PLC0415
        from ..models.get_account_response_200_result_address import GetAccountResponse200ResultAddress # noqa: PLC0415
        from ..models.get_account_response_200_result_caller_scopes import GetAccountResponse200ResultCallerScopes # noqa: PLC0415
        from ..models.get_account_response_200_result_entity_details import GetAccountResponse200ResultEntityDetails # noqa: PLC0415
        from ..models.get_account_response_200_result_features import GetAccountResponse200ResultFeatures # noqa: PLC0415
        client_number = self.client_number

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        is_suspended = self.is_suspended

        entity_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entity_details, Unset):
            entity_details = self.entity_details.to_dict()

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        billing_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address, Unset):
            billing_address = self.billing_address.to_dict()

        billing_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_contact, Unset):
            billing_contact = self.billing_contact.to_dict()

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()

        caller_scopes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.caller_scopes, Unset):
            caller_scopes = self.caller_scopes.to_dict()

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        billing_details: dict[str, Any] | Unset
        if isinstance(self.billing_details, Unset):
            billing_details = UNSET
        else:
            billing_details = self.billing_details.to_dict()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if client_number is not UNSET:
            field_dict["clientNumber"] = client_number
        if status is not UNSET:
            field_dict["status"] = status
        if is_suspended is not UNSET:
            field_dict["isSuspended"] = is_suspended
        if entity_details is not UNSET:
            field_dict["entityDetails"] = entity_details
        if address is not UNSET:
            field_dict["address"] = address
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if billing_contact is not UNSET:
            field_dict["billingContact"] = billing_contact
        if features is not UNSET:
            field_dict["features"] = features
        if caller_scopes is not UNSET:
            field_dict["callerScopes"] = caller_scopes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if billing_details is not UNSET:
            field_dict["billingDetails"] = billing_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_billing_address import AccountBillingAddress # noqa: PLC0415
        from ..models.account_billing_contact import AccountBillingContact # noqa: PLC0415
        from ..models.credit_position import CreditPosition # noqa: PLC0415
        from ..models.get_account_response_200_result_address import GetAccountResponse200ResultAddress # noqa: PLC0415
        from ..models.get_account_response_200_result_caller_scopes import GetAccountResponse200ResultCallerScopes # noqa: PLC0415
        from ..models.get_account_response_200_result_entity_details import GetAccountResponse200ResultEntityDetails # noqa: PLC0415
        from ..models.get_account_response_200_result_features import GetAccountResponse200ResultFeatures # noqa: PLC0415
        d = dict(src_dict)
        client_number = d.pop("clientNumber", UNSET)

        _status = d.pop("status", UNSET)
        status: GetAccountResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_account_response_200_result_status(_status)




        is_suspended = d.pop("isSuspended", UNSET)

        _entity_details = d.pop("entityDetails", UNSET)
        entity_details: GetAccountResponse200ResultEntityDetails | Unset
        if isinstance(_entity_details,  Unset):
            entity_details = UNSET
        else:
            entity_details = GetAccountResponse200ResultEntityDetails.from_dict(_entity_details)




        _address = d.pop("address", UNSET)
        address: GetAccountResponse200ResultAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = GetAccountResponse200ResultAddress.from_dict(_address)




        _billing_address = d.pop("billingAddress", UNSET)
        billing_address: AccountBillingAddress | Unset
        if isinstance(_billing_address,  Unset):
            billing_address = UNSET
        else:
            billing_address = AccountBillingAddress.from_dict(_billing_address)




        _billing_contact = d.pop("billingContact", UNSET)
        billing_contact: AccountBillingContact | Unset
        if isinstance(_billing_contact,  Unset):
            billing_contact = UNSET
        else:
            billing_contact = AccountBillingContact.from_dict(_billing_contact)




        _features = d.pop("features", UNSET)
        features: GetAccountResponse200ResultFeatures | Unset
        if isinstance(_features,  Unset):
            features = UNSET
        else:
            features = GetAccountResponse200ResultFeatures.from_dict(_features)




        _caller_scopes = d.pop("callerScopes", UNSET)
        caller_scopes: GetAccountResponse200ResultCallerScopes | Unset
        if isinstance(_caller_scopes,  Unset):
            caller_scopes = UNSET
        else:
            caller_scopes = GetAccountResponse200ResultCallerScopes.from_dict(_caller_scopes)




        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_billing_details(data: object) -> CreditPosition | Unset:
            if isinstance(data, Unset):
                return data
            if not isinstance(data, dict):
                raise TypeError()
            billing_details_prepaid_account = CreditPosition.from_dict(data)



            return billing_details_prepaid_account

        billing_details = _parse_billing_details(d.pop("billingDetails", UNSET))


        get_account_response_200_result = cls(
            client_number=client_number,
            status=status,
            is_suspended=is_suspended,
            entity_details=entity_details,
            address=address,
            billing_address=billing_address,
            billing_contact=billing_contact,
            features=features,
            caller_scopes=caller_scopes,
            created_at=created_at,
            updated_at=updated_at,
            billing_details=billing_details,
        )


        get_account_response_200_result.additional_properties = d
        return get_account_response_200_result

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
