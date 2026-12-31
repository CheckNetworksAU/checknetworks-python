from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="CreateColocationOrderBody")



@_attrs_define
class CreateColocationOrderBody:
    """ 
        Attributes:
            site_id (str): The site's code, from `GET /colocation/sites`. Example: SYD1.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            requested_power_amps (int | None | Unset): The power you need, in amps, when more than the tier includes.
            notes (None | str | Unset):
            end_user (None | str | Unset): The end user the rack is for, by its public number. It must be one of your end
                users, and not archived. Any other number is a 422. A label for your own records: nothing is billed to the end
                user for it. Example: 100042.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
     """

    site_id: str
    sell_unit: ColocationSellUnit
    requested_power_amps: int | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        site_id = self.site_id

        sell_unit: str = self.sell_unit

        requested_power_amps: int | None | Unset
        if isinstance(self.requested_power_amps, Unset):
            requested_power_amps = UNSET
        else:
            requested_power_amps = self.requested_power_amps

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "siteId": site_id,
            "sellUnit": sell_unit,
        })
        if requested_power_amps is not UNSET:
            field_dict["requestedPowerAmps"] = requested_power_amps
        if notes is not UNSET:
            field_dict["notes"] = notes
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        site_id = d.pop("siteId")

        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_requested_power_amps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requested_power_amps = _parse_requested_power_amps(d.pop("requestedPowerAmps", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        create_colocation_order_body = cls(
            site_id=site_id,
            sell_unit=sell_unit,
            requested_power_amps=requested_power_amps,
            notes=notes,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
        )


        create_colocation_order_body.additional_properties = d
        return create_colocation_order_body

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
