from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_product_orders_nhas_body_installation_workforce import check_post_product_orders_nhas_body_installation_workforce
from ..models.post_product_orders_nhas_body_installation_workforce import PostProductOrdersNhasBodyInstallationWorkforce
from ..models.post_product_orders_nhas_body_transfer_type import check_post_product_orders_nhas_body_transfer_type
from ..models.post_product_orders_nhas_body_transfer_type import PostProductOrdersNhasBodyTransferType
from ..models.post_product_orders_nhas_body_vlan_mode import check_post_product_orders_nhas_body_vlan_mode
from ..models.post_product_orders_nhas_body_vlan_mode import PostProductOrdersNhasBodyVlanMode
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PostProductOrdersNhasBody")



@_attrs_define
class PostProductOrdersNhasBody:
    """ 
        Attributes:
            loc_id (str): The NBN Location ID for the premises the order is for.
            bandwidth_product_sku (str): Product SKU of the Bandwidth Product being ordered.
                This controls which Service Layer (Layer 2 or Layer 3) this Order can be Provisioned with.
                Use the Product Qualification > Eligible Bandwidth Products API to find selectable options for the Location (LOC
                #)
            order_reference (str): Your Reference Number for this order. Max of 35 characters.
                Only alphabetic characters ("a-Z"), numbers ("0-9"), underscores ("_"), hyphens ("-") and periods (".") are
                allowed.

                EXAMPLES:
                 - "New.Foo_BAR-2020-09-20"
                 - "ExampleCompanyName"
                 - "JaneCitizen-123456"
                 - "Reseller.EndUser.123456"
            ntd_id (str): The Reference Number of the Network Termination Device (NTD) to place the order against.
                Specify "NEW" in this field to order against a new NTD.
            informed_consent (bool): Verification that the End User has provided Informed Consent for this order to be
                placed.
            restoration_sla_sku (str | Unset): (Optional) Product SKU of the Service Restoration SLA.
                If omitted, the Standard SLA ("NBN-SLA-TC4-STD") is applied.
                Indicates how quick NBN responds should this service be affected by an issue, depending upon the SLA Region.
                Response times are Business Hours unless a (24/7) SLA is selected.
                Enhanced or Premium SLAs may incur an additional monthly cost.
                Bundled SLA Product SKUs will only be accepted when provided with an eligible Bandwidth Product SKU.
                Use the Product Qualification > Eligible Restoration SLA Products API to find selectable options for the
                Location (LOC #).
            end_user_ref (str | Unset): NOT ACCEPTED: supplying this field returns 422. The platform assigns the End User;
                this API has no End User (Party) records.
                The Reference (EUP #) of the End User to associate this Order to.

                EXAMPLES:
                 - "EUP000000000000"
            priority_assist (bool | Unset): (Optional) Whether Priority Assistance is required.
                Defaults to "false" if value not set.
                Only specify "true" where the end user is eligible for a Downstream Priority Assistance Service in accordance
                with NBN Co's Wholesale Broadband Agreement.
                "true" is accepted only for a customer on our Priority Assistance register (the end user named in `endUser`, or
                when none is named the account or your own end user, never another end user's); otherwise the order is refused
                with a 422 on `priorityAssist` before anything is drafted. Default: False.
            end_user (str | Unset): (Optional) Ours, not the carrier's `endUserRef`: the number of the end user the order is
                for, as `POST /data/orders` takes it. The order and its service are that end user's. With `priorityAssist` true
                it is that end user's registration that counts; an end user that is not this account's is refused with a 422 on
                `priorityAssist`, or on `endUser` without the flag.
            appointment_id (str | Unset): (Conditional) NBN Appointment ID to attach to this order.
                An Appointment with Demand Type "Standard Install" is required for premises with:
                 - Service Class 21
                 - Service Class 22
                 - Service Class 23
                 - Service Class 24 when ordering a new NTD
            transfer_type (PostProductOrdersNhasBodyTransferType | Unset): (Conditional) Service Transfer Type.
                Only applicable to, and is mandatory for Service Transfers.
                 - "Service Transfer" - transfer an existing nbn service from another provider to you.
                 - "Service Transfer Reversal" - recover an existing service that was incorrectly transferred away from you.
                 - "Connect Outstanding" - connect a new service over a line that still has an existing active service not
                controlled by the End User.  This requires time to legally cancel the existing service.
            occupancy_document_id (UUID | Unset): (Optional, ours) On a Connect Outstanding, the `id` of a proof of
                occupancy uploaded with `POST /data/occupancy-documents`: evidence that the End User occupies the premises. It
                is kept with the order and used by that order only: a retry with the same `orderReference` may name it again.
                Another account's, or one another order used, is a 422.
            service_ref (str | Unset): (Conditional) Service ID (AVC #) for Service Transfer.
                Only applicable to, and is mandatory for, Service Transfers.

                IMPORTANT > Validate the AVC # against the CPI # or NTD + UNI Port using the SQ Single Site API first.
            customer_authority_date (datetime.date | datetime.datetime | Unset): (Conditional) Date the Customer authorised
                this order, as `YYYY-MM-DD` (a date-time is read as its date). Must be within the last 45 calendar days only.
                This is only applicable to Service Transfers and required if `transferType` is "Service Transfer" or "Connect
                Outstanding".
            installation_workforce (PostProductOrdersNhasBodyInstallationWorkforce | Unset): (Conditional) Who installs the
                NTD.

                Service Class 21 and 22: "NBN Co Install" — a technician
                attends.

                Service Class 23: "NBN Co Install" for a technician, or
                "NBN Co Install End User" for a self-install, where nbn
                delivers the NTD and the delivery fields below apply.

                Service Class 24: must NOT be supplied unless the order also
                requests a new NTD — there is nothing to install.
            delivery_contact_type (str | Unset): (Conditional) The type of contact to receive the NTD delivery.
                Required for Service Class 23 locations that are awaiting the delivery of the NTD.
            delivery_contact_name (str | Unset): (Conditional) The name of the contact person to receive the NTD delivery.
                Required for Service Class 23 locations that are awaiting the delivery of the NTD.
            delivery_contact_phone (str | Unset): (Conditional) The phone number of the contact person to receive the NTD
                delivery.
                Required for Service Class 23 locations that are awaiting the delivery of the NTD.
            delivery_contact_email (str | Unset): (Optional) The email address of the contact person to receive the NTD
                delivery.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD.
            delivery_instructions (str | Unset): (Optional) Custom instructions for the delivery of the NTD.
                Only specify for Service Class 23 locations that are awaiting the delivery of the NTD.
            authorised_to_leave (bool | Unset): (Optional) Is the delivery agent authorised to leave the NTD at the Delivery
                Address if the Delivery Contact is not present at the time?
                Only specify for Service Class 23 locations that are awaiting the delivery of the NTD.
            deliver_to_location (bool | Unset): (Conditional) Deliver the NTD to the premises being connected.

                Set false to have it delivered somewhere else, in which case
                the delivery address fields are required.
            delivery_address_line_1 (str | Unset): (Optional) First line of the delivery street address.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD where `deliverToLocation` is
                "false".
            delivery_address_line_2 (str | Unset): (Optional) Second line of the delivery street address.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD where `deliverToLocation` is
                "false".
            delivery_locality_name (str | Unset): (Optional) Town / Suburb / Locality name for the delivery address.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD where `deliverToLocation` is
                "false".
            delivery_state_territory_code (str | Unset): (Optional) State / Territory code for the delivery address.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD where `deliverToLocation` is
                "false".
            delivery_postcode (str | Unset): (Optional) Postal Code for the delivery address.
                Specify for Service Class 23 locations that are awaiting the delivery of the NTD where `deliverToLocation` is
                "false".
            vlan_mode (PostProductOrdersNhasBodyVlanMode | Unset): (Optional) The VLAN Mode determines which Product
                Template will be used when ordering this connection.

                IMPORTANT> Do not specify unless explicitly needed.

                When this field is not specified, "Default-Mapped" will be the assumed value.
                Intended mainly for transitioning existing "Tagged" PPPoE services without needing to change the client CPE
                configuration.

                IMPORTANT> You cannot change this value with a Modify Order. Instead, the service must be cancelled and
                reordered, potentially bringing the service down for 24-48 hours.
            uni_vlan_id (int | Unset): (Conditional) Required if `vlanMode` is "Tagged"
                The UNI VLAN ID # used to tag the service traffic.
                The value should be between 1 and 4094.
     """

    loc_id: str
    bandwidth_product_sku: str
    order_reference: str
    ntd_id: str
    informed_consent: bool
    restoration_sla_sku: str | Unset = UNSET
    end_user_ref: str | Unset = UNSET
    priority_assist: bool | Unset = False
    end_user: str | Unset = UNSET
    appointment_id: str | Unset = UNSET
    transfer_type: PostProductOrdersNhasBodyTransferType | Unset = UNSET
    occupancy_document_id: UUID | Unset = UNSET
    service_ref: str | Unset = UNSET
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET
    installation_workforce: PostProductOrdersNhasBodyInstallationWorkforce | Unset = UNSET
    delivery_contact_type: str | Unset = UNSET
    delivery_contact_name: str | Unset = UNSET
    delivery_contact_phone: str | Unset = UNSET
    delivery_contact_email: str | Unset = UNSET
    delivery_instructions: str | Unset = UNSET
    authorised_to_leave: bool | Unset = UNSET
    deliver_to_location: bool | Unset = UNSET
    delivery_address_line_1: str | Unset = UNSET
    delivery_address_line_2: str | Unset = UNSET
    delivery_locality_name: str | Unset = UNSET
    delivery_state_territory_code: str | Unset = UNSET
    delivery_postcode: str | Unset = UNSET
    vlan_mode: PostProductOrdersNhasBodyVlanMode | Unset = UNSET
    uni_vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        loc_id = self.loc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        order_reference = self.order_reference

        ntd_id = self.ntd_id

        informed_consent = self.informed_consent

        restoration_sla_sku = self.restoration_sla_sku

        end_user_ref = self.end_user_ref

        priority_assist = self.priority_assist

        end_user = self.end_user

        appointment_id = self.appointment_id

        transfer_type: str | Unset = UNSET
        if not isinstance(self.transfer_type, Unset):
            transfer_type = self.transfer_type


        occupancy_document_id: str | Unset = UNSET
        if not isinstance(self.occupancy_document_id, Unset):
            occupancy_document_id = str(self.occupancy_document_id)

        service_ref = self.service_ref

        customer_authority_date: str | Unset
        if isinstance(self.customer_authority_date, Unset):
            customer_authority_date = UNSET
        elif isinstance(self.customer_authority_date, datetime.date):
            customer_authority_date = self.customer_authority_date.isoformat()
        else:
            customer_authority_date = self.customer_authority_date.isoformat()


        installation_workforce: str | Unset = UNSET
        if not isinstance(self.installation_workforce, Unset):
            installation_workforce = self.installation_workforce


        delivery_contact_type = self.delivery_contact_type

        delivery_contact_name = self.delivery_contact_name

        delivery_contact_phone = self.delivery_contact_phone

        delivery_contact_email = self.delivery_contact_email

        delivery_instructions = self.delivery_instructions

        authorised_to_leave = self.authorised_to_leave

        deliver_to_location = self.deliver_to_location

        delivery_address_line_1 = self.delivery_address_line_1

        delivery_address_line_2 = self.delivery_address_line_2

        delivery_locality_name = self.delivery_locality_name

        delivery_state_territory_code = self.delivery_state_territory_code

        delivery_postcode = self.delivery_postcode

        vlan_mode: str | Unset = UNSET
        if not isinstance(self.vlan_mode, Unset):
            vlan_mode = self.vlan_mode


        uni_vlan_id = self.uni_vlan_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "bandwidthProductSku": bandwidth_product_sku,
            "orderReference": order_reference,
            "ntdId": ntd_id,
            "informedConsent": informed_consent,
        })
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if end_user_ref is not UNSET:
            field_dict["endUserRef"] = end_user_ref
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if occupancy_document_id is not UNSET:
            field_dict["occupancyDocumentId"] = occupancy_document_id
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if installation_workforce is not UNSET:
            field_dict["installationWorkforce"] = installation_workforce
        if delivery_contact_type is not UNSET:
            field_dict["deliveryContactType"] = delivery_contact_type
        if delivery_contact_name is not UNSET:
            field_dict["deliveryContactName"] = delivery_contact_name
        if delivery_contact_phone is not UNSET:
            field_dict["deliveryContactPhone"] = delivery_contact_phone
        if delivery_contact_email is not UNSET:
            field_dict["deliveryContactEmail"] = delivery_contact_email
        if delivery_instructions is not UNSET:
            field_dict["deliveryInstructions"] = delivery_instructions
        if authorised_to_leave is not UNSET:
            field_dict["authorisedToLeave"] = authorised_to_leave
        if deliver_to_location is not UNSET:
            field_dict["deliverToLocation"] = deliver_to_location
        if delivery_address_line_1 is not UNSET:
            field_dict["deliveryAddressLine1"] = delivery_address_line_1
        if delivery_address_line_2 is not UNSET:
            field_dict["deliveryAddressLine2"] = delivery_address_line_2
        if delivery_locality_name is not UNSET:
            field_dict["deliveryLocalityName"] = delivery_locality_name
        if delivery_state_territory_code is not UNSET:
            field_dict["deliveryStateTerritoryCode"] = delivery_state_territory_code
        if delivery_postcode is not UNSET:
            field_dict["deliveryPostcode"] = delivery_postcode
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if uni_vlan_id is not UNSET:
            field_dict["uniVlanId"] = uni_vlan_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loc_id = d.pop("locId")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        order_reference = d.pop("orderReference")

        ntd_id = d.pop("ntdId")

        informed_consent = d.pop("informedConsent")

        restoration_sla_sku = d.pop("restorationSlaSku", UNSET)

        end_user_ref = d.pop("endUserRef", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        end_user = d.pop("endUser", UNSET)

        appointment_id = d.pop("appointmentId", UNSET)

        _transfer_type = d.pop("transferType", UNSET)
        transfer_type: PostProductOrdersNhasBodyTransferType | Unset
        if isinstance(_transfer_type,  Unset):
            transfer_type = UNSET
        else:
            transfer_type = check_post_product_orders_nhas_body_transfer_type(_transfer_type)




        _occupancy_document_id = d.pop("occupancyDocumentId", UNSET)
        occupancy_document_id: UUID | Unset
        if isinstance(_occupancy_document_id,  Unset):
            occupancy_document_id = UNSET
        else:
            occupancy_document_id = UUID(_occupancy_document_id)




        service_ref = d.pop("serviceRef", UNSET)

        def _parse_customer_authority_date(data: object) -> datetime.date | datetime.datetime | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_authority_date_type_0 = datetime.date.fromisoformat(data)



                return customer_authority_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            customer_authority_date_type_1 = datetime.datetime.fromisoformat(data)



            return customer_authority_date_type_1

        customer_authority_date = _parse_customer_authority_date(d.pop("customerAuthorityDate", UNSET))


        _installation_workforce = d.pop("installationWorkforce", UNSET)
        installation_workforce: PostProductOrdersNhasBodyInstallationWorkforce | Unset
        if isinstance(_installation_workforce,  Unset):
            installation_workforce = UNSET
        else:
            installation_workforce = check_post_product_orders_nhas_body_installation_workforce(_installation_workforce)




        delivery_contact_type = d.pop("deliveryContactType", UNSET)

        delivery_contact_name = d.pop("deliveryContactName", UNSET)

        delivery_contact_phone = d.pop("deliveryContactPhone", UNSET)

        delivery_contact_email = d.pop("deliveryContactEmail", UNSET)

        delivery_instructions = d.pop("deliveryInstructions", UNSET)

        authorised_to_leave = d.pop("authorisedToLeave", UNSET)

        deliver_to_location = d.pop("deliverToLocation", UNSET)

        delivery_address_line_1 = d.pop("deliveryAddressLine1", UNSET)

        delivery_address_line_2 = d.pop("deliveryAddressLine2", UNSET)

        delivery_locality_name = d.pop("deliveryLocalityName", UNSET)

        delivery_state_territory_code = d.pop("deliveryStateTerritoryCode", UNSET)

        delivery_postcode = d.pop("deliveryPostcode", UNSET)

        _vlan_mode = d.pop("vlanMode", UNSET)
        vlan_mode: PostProductOrdersNhasBodyVlanMode | Unset
        if isinstance(_vlan_mode,  Unset):
            vlan_mode = UNSET
        else:
            vlan_mode = check_post_product_orders_nhas_body_vlan_mode(_vlan_mode)




        uni_vlan_id = d.pop("uniVlanId", UNSET)

        post_product_orders_nhas_body = cls(
            loc_id=loc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_reference=order_reference,
            ntd_id=ntd_id,
            informed_consent=informed_consent,
            restoration_sla_sku=restoration_sla_sku,
            end_user_ref=end_user_ref,
            priority_assist=priority_assist,
            end_user=end_user,
            appointment_id=appointment_id,
            transfer_type=transfer_type,
            occupancy_document_id=occupancy_document_id,
            service_ref=service_ref,
            customer_authority_date=customer_authority_date,
            installation_workforce=installation_workforce,
            delivery_contact_type=delivery_contact_type,
            delivery_contact_name=delivery_contact_name,
            delivery_contact_phone=delivery_contact_phone,
            delivery_contact_email=delivery_contact_email,
            delivery_instructions=delivery_instructions,
            authorised_to_leave=authorised_to_leave,
            deliver_to_location=deliver_to_location,
            delivery_address_line_1=delivery_address_line_1,
            delivery_address_line_2=delivery_address_line_2,
            delivery_locality_name=delivery_locality_name,
            delivery_state_territory_code=delivery_state_territory_code,
            delivery_postcode=delivery_postcode,
            vlan_mode=vlan_mode,
            uni_vlan_id=uni_vlan_id,
        )


        post_product_orders_nhas_body.additional_properties = d
        return post_product_orders_nhas_body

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
