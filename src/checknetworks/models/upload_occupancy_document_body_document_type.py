from typing import Literal

UploadOccupancyDocumentBodyDocumentType = Literal['agentDocumentBondReceipt', 'agentDocumentRentReceipt', 'contractOfSale', 'lease', 'occupantDeclarationUtilityBill', 'ownerDeclarationBondReceipt', 'ownerDeclarationRentReceipt', 'rentalAgreement']

UPLOAD_OCCUPANCY_DOCUMENT_BODY_DOCUMENT_TYPE_VALUES: set[UploadOccupancyDocumentBodyDocumentType] = { 'agentDocumentBondReceipt', 'agentDocumentRentReceipt', 'contractOfSale', 'lease', 'occupantDeclarationUtilityBill', 'ownerDeclarationBondReceipt', 'ownerDeclarationRentReceipt', 'rentalAgreement',  }

def check_upload_occupancy_document_body_document_type(value: str) -> UploadOccupancyDocumentBodyDocumentType:
    if value in UPLOAD_OCCUPANCY_DOCUMENT_BODY_DOCUMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPLOAD_OCCUPANCY_DOCUMENT_BODY_DOCUMENT_TYPE_VALUES!r}")
