from typing import Optional

from killb._helpers import FileInput, encode_id, idempotency_headers, read_file, with_query
from killb.api_requests import ApiRequests
from killb.types.conversions import (ConversionDocumentResponse, CreateConversionInput, CreateConversionResponse,
                                     GetConversionQuery, GetConversionQueryResponse)


class Conversions:
    """
        A class to interact with the Conversion endpoints of the KillB API.

        Methods
        -------
        create(data, idempotency_key=None) -> CreateConversionResponse
        list(query=None) -> GetConversionQueryResponse
        get_by_id(conversion_id) -> CreateConversionResponse
        upload_document(conversion_id, document_type, file, filename=None) -> ConversionDocumentResponse
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def create(self, data: CreateConversionInput, idempotency_key: Optional[str] = None) -> CreateConversionResponse:
        """
            Creates a conversion.

            Parameters
            ----------
            data : CreateConversionInput
                The conversion to create.
            idempotency_key : str, optional
                Sent as the Idempotency-Key header. Retrying with the same key doesn't create a second conversion.
        """
        return self.api_requests.request(method="POST", endpoint="conversions", json=data,
                                         **idempotency_headers(idempotency_key))

    def list(self, query: Optional[GetConversionQuery] = None) -> GetConversionQueryResponse:
        """
            Lists conversions, filtered by status, statusGroup, dates, channelingOperationType, id or externalId.
        """
        return self.api_requests.request(method="GET", endpoint=with_query("conversions", query))

    def get_by_id(self, conversion_id: str) -> CreateConversionResponse:
        """
            Retrieves a conversion by its ID.
        """
        return self.api_requests.request(method="GET", endpoint=f"conversions/{encode_id(conversion_id)}")

    def upload_document(self, conversion_id: str, document_type: str, file: FileInput,
                        filename: Optional[str] = None) -> ConversionDocumentResponse:
        """
            Uploads a document for a conversion as multipart/form-data.

            Parameters
            ----------
            conversion_id : str
                The conversion ID.
            document_type : str
                The document type.
            file : str | Path | bytes | binary file
                A path, the content as bytes, or a file opened in binary mode.
            filename : str, optional
                Defaults to the path's base name, the open file's name or "document".

            Raises
            ------
            FileNotFoundError, TypeError
                Before any request, when the file can't be read or is of an unsupported type.

            Example
            -------
            >>> client.Conversions.upload_document(conversion["id"], "INVOICE", "./invoice.pdf")
        """
        name, content = read_file(file, filename)
        return self.api_requests.request(method="POST", endpoint=f"conversions/{encode_id(conversion_id)}/documents",
                                         data={"documentType": document_type}, files={"file": (name, content)})
