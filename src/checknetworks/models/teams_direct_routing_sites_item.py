from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.teams_direct_routing_sites_item_site import check_teams_direct_routing_sites_item_site
from ..models.teams_direct_routing_sites_item_site import TeamsDirectRoutingSitesItemSite
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.teams_direct_routing_sites_item_options import TeamsDirectRoutingSitesItemOptions
  from ..models.teams_direct_routing_sites_item_verification import TeamsDirectRoutingSitesItemVerification





T = TypeVar("T", bound="TeamsDirectRoutingSitesItem")



@_attrs_define
class TeamsDirectRoutingSitesItem:
    """ 
        Attributes:
            site (TeamsDirectRoutingSitesItemSite): The site, Queensland or New South Wales.
            fqdn (str): The domain to add in Microsoft 365, and the SBC's address in the voice route. Example:
                contoso.qld.teams.checknetworks.tel.
            priority (int): The voice route's priority for this site: 1 for the preferred site, 2 for the other. Example: 1.
            verification (TeamsDirectRoutingSitesItemVerification | Unset): The TXT value that verifies the domain in
                Microsoft 365, set with `PUT /teams-direct-routing/{label}/verification/{site}`, and whether we have published
                it yet.
            options (TeamsDirectRoutingSitesItemOptions | Unset): Whether this site's SBC reaches Microsoft. We send
                Microsoft a SIP OPTIONS ping from each site every minute.
     """

    site: TeamsDirectRoutingSitesItemSite
    fqdn: str
    priority: int
    verification: TeamsDirectRoutingSitesItemVerification | Unset = UNSET
    options: TeamsDirectRoutingSitesItemOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.teams_direct_routing_sites_item_options import TeamsDirectRoutingSitesItemOptions # noqa: PLC0415
        from ..models.teams_direct_routing_sites_item_verification import TeamsDirectRoutingSitesItemVerification # noqa: PLC0415
        site: str = self.site

        fqdn = self.fqdn

        priority = self.priority

        verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.verification, Unset):
            verification = self.verification.to_dict()

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "site": site,
            "fqdn": fqdn,
            "priority": priority,
        })
        if verification is not UNSET:
            field_dict["verification"] = verification
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teams_direct_routing_sites_item_options import TeamsDirectRoutingSitesItemOptions # noqa: PLC0415
        from ..models.teams_direct_routing_sites_item_verification import TeamsDirectRoutingSitesItemVerification # noqa: PLC0415
        d = dict(src_dict)
        site = check_teams_direct_routing_sites_item_site(d.pop("site"))




        fqdn = d.pop("fqdn")

        priority = d.pop("priority")

        _verification = d.pop("verification", UNSET)
        verification: TeamsDirectRoutingSitesItemVerification | Unset
        if isinstance(_verification,  Unset):
            verification = UNSET
        else:
            verification = TeamsDirectRoutingSitesItemVerification.from_dict(_verification)




        _options = d.pop("options", UNSET)
        options: TeamsDirectRoutingSitesItemOptions | Unset
        if isinstance(_options,  Unset):
            options = UNSET
        else:
            options = TeamsDirectRoutingSitesItemOptions.from_dict(_options)




        teams_direct_routing_sites_item = cls(
            site=site,
            fqdn=fqdn,
            priority=priority,
            verification=verification,
            options=options,
        )


        teams_direct_routing_sites_item.additional_properties = d
        return teams_direct_routing_sites_item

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
