from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_state import check_port_state
from ..models.port_state import PortState
from typing import cast






T = TypeVar("T", bound="PortStep")



@_attrs_define
class PortStep:
    """ A port state as the port webhooks name it.

        Attributes:
            id (PortState): A number port's real state: the step it is at, not a summary. The same id
                is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
                Each state waits on one party (`waitingOn`):

                | State | Track | `waitingOn` |
                |---|---|---|
                | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams service the port goes
                to; the port is submitted and its code texted once you do. A port you request by API is never a draft |
                | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the number's holder
                confirms the Porting Authority by the emailed link; resend it if they need a new one. Cancelled after 14 days
                without |
                | `requested` | every port-in | `us`: we check the request and send it to the losing carrier |
                | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for approval |
                | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
                | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the number moves on the day |
                | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was sent |
                | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
                | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move |
                | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
                | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining carrier to take the
                number |
                | `activated` | port-in, finished | null: the number is live on our network |
                | `ported_away` | port-out, finished | null: the number has left |
                | `rejected` | finished | null: refused; `statusReason` says why |
                | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

                A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
                `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
                 Example: ppv_sent.
            name (str): The state's name, as the portal shows it. Example: PPV Sent.
     """

    id: PortState
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str = self.id

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = check_port_state(d.pop("id"))




        name = d.pop("name")

        port_step = cls(
            id=id,
            name=name,
        )


        port_step.additional_properties = d
        return port_step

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
