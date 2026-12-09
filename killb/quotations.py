from killb._helpers import encode_id
from killb.api_requests import ApiRequests
from killb.types.quotations import CreateQuotation, CreateQuotationResponse, SimulateQuotationResponse, UpdateQuotation


class Quotation:
    """
        Quotation class to interact with the KillB API for creating and simulating quotations.

        Attributes
        ----------
        api_requests : ApiRequests
            An instance of the ApiRequests class used for making authenticated API requests.

        Methods
        -------
        create(data: CreateQuotation) -> CreateQuotationResponse
            Creates a new quotation based on the provided data.
        simulate(data: CreateQuotation) -> SimulateQuotationResponse
            Simulates a quotation based on the provided data without actually creating it.
    """
    def __init__(self, api_requests: ApiRequests):
        """
            Initializes the Quotation object with the given api_requests instance.

            Parameters
            ----------
            api_requests : ApiRequests
                An instance of the ApiRequests class used for making authenticated API requests.
        """
        self.api_requests = api_requests

    def create(self, data: CreateQuotation) -> CreateQuotationResponse:
        """
            Creates a new quotation based on the provided data.

            Parameters
            ----------
            data : CreateQuotation
                The data required to create a quotation, including currencies, amount, and methods.

            Returns
            -------
            CreateQuotationResponse
                The response from the API as a dictionary containing the created quotation details.

            Example
            -------
            quotation_data = {
                "fromCurrency": FromCurrency.MXN,
                "toCurrency": ToCurrency.USDC,
                "amount": 1000,
                "amountIsToCurrency": False,
                "cashInMethod": CashInMethod.SPEI,
                "cashOutMethod": CashOutMethod.POLYGON,
                "skipOrder": None
            }

            response = quotation.create(quotation_data)
            print(response)
        """
        return self.api_requests.request(method="POST", endpoint="quotations", json=data)

    def simulate(self, data: CreateQuotation) -> SimulateQuotationResponse:
        """
           Simulates a quotation based on the provided data without actually creating it.

           Parameters
           ----------
           data : CreateQuotation
               The data required to simulate a quotation, including currencies, amount, and methods.

           Returns
           -------
           SimulateQuotationResponse
               The response from the API as a dictionary containing the simulated quotation details.

           Example
           -------
           quotation_data = {
               "fromCurrency": FromCurrency.MXN,
               "toCurrency": ToCurrency.USDC,
               "amount": 1000,
               "amountIsToCurrency": False,
               "cashInMethod": CashInMethod.SPEI,
               "cashOutMethod": CashOutMethod.POLYGON,
               "skipOrder": None
           }

           response = quotation.simulate(quotation_data)
           print(response)
        """
        return self.api_requests.request(method="POST", endpoint="quotations/simulation", json=data)

    def get_by_id(self, quotation_id: str) -> CreateQuotationResponse:
        """
            Retrieves a quotation by its ID.
        """
        return self.api_requests.request(method="GET", endpoint=f"quotations/{encode_id(quotation_id)}")

    def update(self, quotation_id: str, data: UpdateQuotation) -> CreateQuotationResponse:
        """
            Edits a quotation's amounts.

            Example
            -------
            >>> client.Quotation.update(quotation["id"], {"fromAmount": 100, "toAmount": 400000})
        """
        return self.api_requests.request(method="PATCH", endpoint=f"quotations/{encode_id(quotation_id)}", json=data)
