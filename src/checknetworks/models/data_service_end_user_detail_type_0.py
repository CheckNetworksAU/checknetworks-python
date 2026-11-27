from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceEndUserDetailType0")



@_attrs_define
class DataServiceEndUserDetailType0:
    """ Present only with `expand=endUser`. It is the end user in full, or null when the service has none.

        Attributes:
            end_user (str): The end user's public number, as `endUser`. Example: 100042.
            name (str):  Example: Acme Pty Ltd.
            type_ (None | str):
            status (None | str):
            business_name (None | str):
            trading_name (None | str):
            email (None | str):
            phone (None | str):
            external_reference (None | str): Your own reference for the end user.
            created_at (datetime.datetime | None):
     """

    end_user: str
    name: str
    type_: None | str
    status: None | str
    business_name: None | str
    trading_name: None | str
    email: None | str
    phone: None | str
    external_reference: None | str
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        name = self.name

        type_: None | str
        type_ = self.type_

        status: None | str
        status = self.status

        business_name: None | str
        business_name = self.business_name

        trading_name: None | str
        trading_name = self.trading_name

        email: None | str
        email = self.email

        phone: None | str
        phone = self.phone

        external_reference: None | str
        external_reference = self.external_reference

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "name": name,
            "type": type_,
            "status": status,
            "businessName": business_name,
            "tradingName": trading_name,
            "email": email,
            "phone": phone,
            "externalReference": external_reference,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user = d.pop("endUser")

        name = d.pop("name")

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_business_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        business_name = _parse_business_name(d.pop("businessName"))


        def _parse_trading_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trading_name = _parse_trading_name(d.pop("tradingName"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phone = _parse_phone(d.pop("phone"))


        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        data_service_end_user_detail_type_0 = cls(
            end_user=end_user,
            name=name,
            type_=type_,
            status=status,
            business_name=business_name,
            trading_name=trading_name,
            email=email,
            phone=phone,
            external_reference=external_reference,
            created_at=created_at,
        )


        data_service_end_user_detail_type_0.additional_properties = d
        return data_service_end_user_detail_type_0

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
