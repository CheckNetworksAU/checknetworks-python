from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.get_retail_plan_response_200_result_draft_drift_type_0 import GetRetailPlanResponse200ResultDraftDriftType0
  from ..models.retail_plan_versions_item import RetailPlanVersionsItem





T = TypeVar("T", bound="GetRetailPlanResponse200Result")



@_attrs_define
class GetRetailPlanResponse200Result:
    """ 
        Attributes:
            id (UUID | Unset): The plan's public ID. Example: 1d6f3b84-7e2a-4c91-a5d0-6b9e2f4c8a17.
            code (str | Unset): The plan's code, unique across all plans. Example: RETAIL-830100-MOB.
            name (str | Unset):  Example: Mobile Benefits.
            description (None | str | Unset):
            currency (str | Unset):  Example: AUD.
            archived (bool | Unset): You cannot give an archived plan to another service. Services already on it keep being
                rated by it.
            working_version (int | None | Unset): The version an edit starts from. It is the draft, else the version in
                effect, else the latest. Null for a plan with no version yet. Example: 2.
            effective_version (int | None | Unset): The published version that prices calls today, or null. Example: 1.
            draft_version (int | None | Unset): The open draft, or null when there is none. Example: 2.
            assigned_services (int | Unset): How many of your end users' services the plan is pinned to. Example: 12.
            versions (list[RetailPlanVersionsItem] | Unset): Every version, oldest first.
            created_at (datetime.datetime | None | Unset):
            draft_drift (GetRetailPlanResponse200ResultDraftDriftType0 | None | Unset):
     """

    id: UUID | Unset = UNSET
    code: str | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    currency: str | Unset = UNSET
    archived: bool | Unset = UNSET
    working_version: int | None | Unset = UNSET
    effective_version: int | None | Unset = UNSET
    draft_version: int | None | Unset = UNSET
    assigned_services: int | Unset = UNSET
    versions: list[RetailPlanVersionsItem] | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    draft_drift: GetRetailPlanResponse200ResultDraftDriftType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_retail_plan_response_200_result_draft_drift_type_0 import GetRetailPlanResponse200ResultDraftDriftType0 # noqa: PLC0415
        from ..models.retail_plan_versions_item import RetailPlanVersionsItem # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code = self.code

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        currency = self.currency

        archived = self.archived

        working_version: int | None | Unset
        if isinstance(self.working_version, Unset):
            working_version = UNSET
        else:
            working_version = self.working_version

        effective_version: int | None | Unset
        if isinstance(self.effective_version, Unset):
            effective_version = UNSET
        else:
            effective_version = self.effective_version

        draft_version: int | None | Unset
        if isinstance(self.draft_version, Unset):
            draft_version = UNSET
        else:
            draft_version = self.draft_version

        assigned_services = self.assigned_services

        versions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = []
            for versions_item_data in self.versions:
                versions_item = versions_item_data.to_dict()
                versions.append(versions_item)



        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        draft_drift: dict[str, Any] | None | Unset
        if isinstance(self.draft_drift, Unset):
            draft_drift = UNSET
        elif isinstance(self.draft_drift, GetRetailPlanResponse200ResultDraftDriftType0):
            draft_drift = self.draft_drift.to_dict()
        else:
            draft_drift = self.draft_drift


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if currency is not UNSET:
            field_dict["currency"] = currency
        if archived is not UNSET:
            field_dict["archived"] = archived
        if working_version is not UNSET:
            field_dict["workingVersion"] = working_version
        if effective_version is not UNSET:
            field_dict["effectiveVersion"] = effective_version
        if draft_version is not UNSET:
            field_dict["draftVersion"] = draft_version
        if assigned_services is not UNSET:
            field_dict["assignedServices"] = assigned_services
        if versions is not UNSET:
            field_dict["versions"] = versions
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if draft_drift is not UNSET:
            field_dict["draftDrift"] = draft_drift

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_retail_plan_response_200_result_draft_drift_type_0 import GetRetailPlanResponse200ResultDraftDriftType0 # noqa: PLC0415
        from ..models.retail_plan_versions_item import RetailPlanVersionsItem # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        code = d.pop("code", UNSET)

        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        currency = d.pop("currency", UNSET)

        archived = d.pop("archived", UNSET)

        def _parse_working_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        working_version = _parse_working_version(d.pop("workingVersion", UNSET))


        def _parse_effective_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        effective_version = _parse_effective_version(d.pop("effectiveVersion", UNSET))


        def _parse_draft_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        draft_version = _parse_draft_version(d.pop("draftVersion", UNSET))


        assigned_services = d.pop("assignedServices", UNSET)

        _versions = d.pop("versions", UNSET)
        versions: list[RetailPlanVersionsItem] | Unset = UNSET
        if _versions is not UNSET:
            versions = []
            for versions_item_data in _versions:
                versions_item = RetailPlanVersionsItem.from_dict(versions_item_data)



                versions.append(versions_item)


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


        def _parse_draft_drift(data: object) -> GetRetailPlanResponse200ResultDraftDriftType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_drift_type_0 = GetRetailPlanResponse200ResultDraftDriftType0.from_dict(data)



                return draft_drift_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetRetailPlanResponse200ResultDraftDriftType0 | None | Unset, data)

        draft_drift = _parse_draft_drift(d.pop("draftDrift", UNSET))


        get_retail_plan_response_200_result = cls(
            id=id,
            code=code,
            name=name,
            description=description,
            currency=currency,
            archived=archived,
            working_version=working_version,
            effective_version=effective_version,
            draft_version=draft_version,
            assigned_services=assigned_services,
            versions=versions,
            created_at=created_at,
            draft_drift=draft_drift,
        )


        get_retail_plan_response_200_result.additional_properties = d
        return get_retail_plan_response_200_result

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
