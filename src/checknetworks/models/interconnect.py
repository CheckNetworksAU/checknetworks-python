from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.interconnect_mode import check_interconnect_mode
from ..models.interconnect_mode import InterconnectMode
from ..models.interconnect_port_state import check_interconnect_port_state
from ..models.interconnect_port_state import InterconnectPortState
from ..models.interconnect_status import check_interconnect_status
from ..models.interconnect_status import InterconnectStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.interconnect_pending_tags_item import InterconnectPendingTagsItem
  from ..models.interconnect_reserved_tags_item import InterconnectReservedTagsItem
  from ..models.interconnect_tags_in_use_item import InterconnectTagsInUseItem





T = TypeVar("T", bound="Interconnect")



@_attrs_define
class Interconnect:
    """ One of your interconnects: your own port on our switch, where layer 2 handoff services and private network sites are
    handed to you.

        Attributes:
            id (UUID): The interconnect. Every call names it `interconnectId`: the layer 2 destinations and provisioning
                calls too, where the older `interconnectRef` and `handoff` are kept for compatibility.
            name (str): The interconnect's name, as the portal and the `interconnect.down` and `interconnect.up` webhooks
                show it: the name we gave the port, such as `BNE-IC-01`, or `Interconnect` and the first 8 characters of its
                `id` when it has none. Example: BNE-IC-01.
            status (InterconnectStatus): `commissioning` until we have set the port up, `active` once services can be
                ordered on it, `disabled` once it is closed.
            mode (InterconnectMode): `single`: one tag per service on the port. `per_poi`: one tag per POI, with the
                carrier's own tag for each service inside it.
            port_state (InterconnectPortState): The port's own state, read from our switch every minute. It is
                `waiting_for_link` until the port is first up, then `up`, or `down` if it drops.
            reserved_tags (list[InterconnectReservedTagsItem]): The tags the port reserves: on a `per_poi` interconnect,
                each POI's tag, lowest first. No service or network site can take one. Empty on a `single` interconnect.
            tags_in_use (list[InterconnectTagsInUseItem]): The tags in use on the port, lowest first, each with the service
                or private network site that holds it. A suspended service keeps its tag.
            pending_tags (list[InterconnectPendingTagsItem]): The tags your pending orders have chosen on the port, or were
                given when you provisioned them, and that are not yet built, lowest first. A tag check on one of these warns,
                naming the order.
            href (str | Unset): This interconnect's own link.
            site (None | str | Unset): The network site (data centre region) the port is at, such as `qld`. Null until the
                port's switch is recorded, or when the site cannot be read at the time of the request; the rest of the
                interconnect is still returned.
            lldp_neighbour (None | str | Unset): The system name your device on the port sends over LLDP, while the port is
                up. Null otherwise.
            contracted_mbps (int | None | Unset): The port size you bought, in Mbps. Null until it is recorded.
     """

    id: UUID
    name: str
    status: InterconnectStatus
    mode: InterconnectMode
    port_state: InterconnectPortState
    reserved_tags: list[InterconnectReservedTagsItem]
    tags_in_use: list[InterconnectTagsInUseItem]
    pending_tags: list[InterconnectPendingTagsItem]
    href: str | Unset = UNSET
    site: None | str | Unset = UNSET
    lldp_neighbour: None | str | Unset = UNSET
    contracted_mbps: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.interconnect_pending_tags_item import InterconnectPendingTagsItem # noqa: PLC0415
        from ..models.interconnect_reserved_tags_item import InterconnectReservedTagsItem # noqa: PLC0415
        from ..models.interconnect_tags_in_use_item import InterconnectTagsInUseItem # noqa: PLC0415
        id = str(self.id)

        name = self.name

        status: str = self.status

        mode: str = self.mode

        port_state: str = self.port_state

        reserved_tags = []
        for reserved_tags_item_data in self.reserved_tags:
            reserved_tags_item = reserved_tags_item_data.to_dict()
            reserved_tags.append(reserved_tags_item)



        tags_in_use = []
        for tags_in_use_item_data in self.tags_in_use:
            tags_in_use_item = tags_in_use_item_data.to_dict()
            tags_in_use.append(tags_in_use_item)



        pending_tags = []
        for pending_tags_item_data in self.pending_tags:
            pending_tags_item = pending_tags_item_data.to_dict()
            pending_tags.append(pending_tags_item)



        href = self.href

        site: None | str | Unset
        if isinstance(self.site, Unset):
            site = UNSET
        else:
            site = self.site

        lldp_neighbour: None | str | Unset
        if isinstance(self.lldp_neighbour, Unset):
            lldp_neighbour = UNSET
        else:
            lldp_neighbour = self.lldp_neighbour

        contracted_mbps: int | None | Unset
        if isinstance(self.contracted_mbps, Unset):
            contracted_mbps = UNSET
        else:
            contracted_mbps = self.contracted_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "status": status,
            "mode": mode,
            "portState": port_state,
            "reservedTags": reserved_tags,
            "tagsInUse": tags_in_use,
            "pendingTags": pending_tags,
        })
        if href is not UNSET:
            field_dict["href"] = href
        if site is not UNSET:
            field_dict["site"] = site
        if lldp_neighbour is not UNSET:
            field_dict["lldpNeighbour"] = lldp_neighbour
        if contracted_mbps is not UNSET:
            field_dict["contractedMbps"] = contracted_mbps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interconnect_pending_tags_item import InterconnectPendingTagsItem # noqa: PLC0415
        from ..models.interconnect_reserved_tags_item import InterconnectReservedTagsItem # noqa: PLC0415
        from ..models.interconnect_tags_in_use_item import InterconnectTagsInUseItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        status = check_interconnect_status(d.pop("status"))




        mode = check_interconnect_mode(d.pop("mode"))




        port_state = check_interconnect_port_state(d.pop("portState"))




        reserved_tags = []
        _reserved_tags = d.pop("reservedTags")
        for reserved_tags_item_data in (_reserved_tags):
            reserved_tags_item = InterconnectReservedTagsItem.from_dict(reserved_tags_item_data)



            reserved_tags.append(reserved_tags_item)


        tags_in_use = []
        _tags_in_use = d.pop("tagsInUse")
        for tags_in_use_item_data in (_tags_in_use):
            tags_in_use_item = InterconnectTagsInUseItem.from_dict(tags_in_use_item_data)



            tags_in_use.append(tags_in_use_item)


        pending_tags = []
        _pending_tags = d.pop("pendingTags")
        for pending_tags_item_data in (_pending_tags):
            pending_tags_item = InterconnectPendingTagsItem.from_dict(pending_tags_item_data)



            pending_tags.append(pending_tags_item)


        href = d.pop("href", UNSET)

        def _parse_site(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site = _parse_site(d.pop("site", UNSET))


        def _parse_lldp_neighbour(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lldp_neighbour = _parse_lldp_neighbour(d.pop("lldpNeighbour", UNSET))


        def _parse_contracted_mbps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contracted_mbps = _parse_contracted_mbps(d.pop("contractedMbps", UNSET))


        interconnect = cls(
            id=id,
            name=name,
            status=status,
            mode=mode,
            port_state=port_state,
            reserved_tags=reserved_tags,
            tags_in_use=tags_in_use,
            pending_tags=pending_tags,
            href=href,
            site=site,
            lldp_neighbour=lldp_neighbour,
            contracted_mbps=contracted_mbps,
        )


        interconnect.additional_properties = d
        return interconnect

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
