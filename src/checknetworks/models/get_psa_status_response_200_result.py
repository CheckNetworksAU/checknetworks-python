from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_psa_status_response_200_result_status_type_1 import check_get_psa_status_response_200_result_status_type_1
from ..models.get_psa_status_response_200_result_status_type_1 import GetPsaStatusResponse200ResultStatusType1
from ..models.get_psa_status_response_200_result_status_type_2_type_1 import check_get_psa_status_response_200_result_status_type_2_type_1
from ..models.get_psa_status_response_200_result_status_type_2_type_1 import GetPsaStatusResponse200ResultStatusType2Type1
from ..models.get_psa_status_response_200_result_status_type_3_type_1 import check_get_psa_status_response_200_result_status_type_3_type_1
from ..models.get_psa_status_response_200_result_status_type_3_type_1 import GetPsaStatusResponse200ResultStatusType3Type1
from ..models.get_psa_status_response_200_result_who_bills_type_1 import check_get_psa_status_response_200_result_who_bills_type_1
from ..models.get_psa_status_response_200_result_who_bills_type_1 import GetPsaStatusResponse200ResultWhoBillsType1
from ..models.get_psa_status_response_200_result_who_bills_type_2_type_1 import check_get_psa_status_response_200_result_who_bills_type_2_type_1
from ..models.get_psa_status_response_200_result_who_bills_type_2_type_1 import GetPsaStatusResponse200ResultWhoBillsType2Type1
from ..models.get_psa_status_response_200_result_who_bills_type_3_type_1 import check_get_psa_status_response_200_result_who_bills_type_3_type_1
from ..models.get_psa_status_response_200_result_who_bills_type_3_type_1 import GetPsaStatusResponse200ResultWhoBillsType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_psa_status_response_200_result_counts import GetPsaStatusResponse200ResultCounts
  from ..models.get_psa_status_response_200_result_providers_item import GetPsaStatusResponse200ResultProvidersItem





T = TypeVar("T", bound="GetPsaStatusResponse200Result")



@_attrs_define
class GetPsaStatusResponse200Result:
    """ 
        Attributes:
            connected (bool | Unset):
            provider (None | str | Unset): The PSA's key, as `providers` lists it. Example: halopsa.
            provider_name (None | str | Unset):  Example: HaloPSA.
            status (GetPsaStatusResponse200ResultStatusType1 | GetPsaStatusResponse200ResultStatusType2Type1 |
                GetPsaStatusResponse200ResultStatusType3Type1 | None | Unset): `failed` once the PSA refused a call; `lastError`
                says why.
            last_error (None | str | Unset):
            who_bills (GetPsaStatusResponse200ResultWhoBillsType1 | GetPsaStatusResponse200ResultWhoBillsType2Type1 |
                GetPsaStatusResponse200ResultWhoBillsType3Type1 | None | Unset): `psa`: your PSA invoices your linked end users.
                Each bill run
                sends it their charges, and we issue them no invoice of ours.
                `us`: we invoice them as usual and your PSA gets a copy.
            push_from (datetime.datetime | None | Unset): Only what is billed from this time on is sent.
            linked_end_users (int | Unset):
            counts (GetPsaStatusResponse200ResultCounts | Unset):
            providers (list[GetPsaStatusResponse200ResultProvidersItem] | Unset):
     """

    connected: bool | Unset = UNSET
    provider: None | str | Unset = UNSET
    provider_name: None | str | Unset = UNSET
    status: GetPsaStatusResponse200ResultStatusType1 | GetPsaStatusResponse200ResultStatusType2Type1 | GetPsaStatusResponse200ResultStatusType3Type1 | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    who_bills: GetPsaStatusResponse200ResultWhoBillsType1 | GetPsaStatusResponse200ResultWhoBillsType2Type1 | GetPsaStatusResponse200ResultWhoBillsType3Type1 | None | Unset = UNSET
    push_from: datetime.datetime | None | Unset = UNSET
    linked_end_users: int | Unset = UNSET
    counts: GetPsaStatusResponse200ResultCounts | Unset = UNSET
    providers: list[GetPsaStatusResponse200ResultProvidersItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_psa_status_response_200_result_counts import GetPsaStatusResponse200ResultCounts # noqa: PLC0415
        from ..models.get_psa_status_response_200_result_providers_item import GetPsaStatusResponse200ResultProvidersItem # noqa: PLC0415
        connected = self.connected

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        provider_name: None | str | Unset
        if isinstance(self.provider_name, Unset):
            provider_name = UNSET
        else:
            provider_name = self.provider_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        else:
            status = self.status

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        who_bills: None | str | Unset
        if isinstance(self.who_bills, Unset):
            who_bills = UNSET
        elif isinstance(self.who_bills, str):
            who_bills = self.who_bills
        elif isinstance(self.who_bills, str):
            who_bills = self.who_bills
        elif isinstance(self.who_bills, str):
            who_bills = self.who_bills
        else:
            who_bills = self.who_bills

        push_from: None | str | Unset
        if isinstance(self.push_from, Unset):
            push_from = UNSET
        elif isinstance(self.push_from, datetime.datetime):
            push_from = self.push_from.isoformat()
        else:
            push_from = self.push_from

        linked_end_users = self.linked_end_users

        counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts, Unset):
            counts = self.counts.to_dict()

        providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.providers, Unset):
            providers = []
            for providers_item_data in self.providers:
                providers_item = providers_item_data.to_dict()
                providers.append(providers_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if connected is not UNSET:
            field_dict["connected"] = connected
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_name is not UNSET:
            field_dict["providerName"] = provider_name
        if status is not UNSET:
            field_dict["status"] = status
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if who_bills is not UNSET:
            field_dict["whoBills"] = who_bills
        if push_from is not UNSET:
            field_dict["pushFrom"] = push_from
        if linked_end_users is not UNSET:
            field_dict["linkedEndUsers"] = linked_end_users
        if counts is not UNSET:
            field_dict["counts"] = counts
        if providers is not UNSET:
            field_dict["providers"] = providers

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_psa_status_response_200_result_counts import GetPsaStatusResponse200ResultCounts # noqa: PLC0415
        from ..models.get_psa_status_response_200_result_providers_item import GetPsaStatusResponse200ResultProvidersItem # noqa: PLC0415
        d = dict(src_dict)
        connected = d.pop("connected", UNSET)

        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))


        def _parse_provider_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_name = _parse_provider_name(d.pop("providerName", UNSET))


        def _parse_status(data: object) -> GetPsaStatusResponse200ResultStatusType1 | GetPsaStatusResponse200ResultStatusType2Type1 | GetPsaStatusResponse200ResultStatusType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = check_get_psa_status_response_200_result_status_type_1(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = check_get_psa_status_response_200_result_status_type_2_type_1(data)



                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = check_get_psa_status_response_200_result_status_type_3_type_1(data)



                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetPsaStatusResponse200ResultStatusType1 | GetPsaStatusResponse200ResultStatusType2Type1 | GetPsaStatusResponse200ResultStatusType3Type1 | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        def _parse_who_bills(data: object) -> GetPsaStatusResponse200ResultWhoBillsType1 | GetPsaStatusResponse200ResultWhoBillsType2Type1 | GetPsaStatusResponse200ResultWhoBillsType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                who_bills_type_1 = check_get_psa_status_response_200_result_who_bills_type_1(data)



                return who_bills_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                who_bills_type_2_type_1 = check_get_psa_status_response_200_result_who_bills_type_2_type_1(data)



                return who_bills_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                who_bills_type_3_type_1 = check_get_psa_status_response_200_result_who_bills_type_3_type_1(data)



                return who_bills_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetPsaStatusResponse200ResultWhoBillsType1 | GetPsaStatusResponse200ResultWhoBillsType2Type1 | GetPsaStatusResponse200ResultWhoBillsType3Type1 | None | Unset, data)

        who_bills = _parse_who_bills(d.pop("whoBills", UNSET))


        def _parse_push_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                push_from_type_0 = datetime.datetime.fromisoformat(data)



                return push_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        push_from = _parse_push_from(d.pop("pushFrom", UNSET))


        linked_end_users = d.pop("linkedEndUsers", UNSET)

        _counts = d.pop("counts", UNSET)
        counts: GetPsaStatusResponse200ResultCounts | Unset
        if isinstance(_counts,  Unset):
            counts = UNSET
        else:
            counts = GetPsaStatusResponse200ResultCounts.from_dict(_counts)




        _providers = d.pop("providers", UNSET)
        providers: list[GetPsaStatusResponse200ResultProvidersItem] | Unset = UNSET
        if _providers is not UNSET:
            providers = []
            for providers_item_data in _providers:
                providers_item = GetPsaStatusResponse200ResultProvidersItem.from_dict(providers_item_data)



                providers.append(providers_item)


        get_psa_status_response_200_result = cls(
            connected=connected,
            provider=provider,
            provider_name=provider_name,
            status=status,
            last_error=last_error,
            who_bills=who_bills,
            push_from=push_from,
            linked_end_users=linked_end_users,
            counts=counts,
            providers=providers,
        )


        get_psa_status_response_200_result.additional_properties = d
        return get_psa_status_response_200_result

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
