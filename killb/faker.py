from killb.api_requests import ApiRequests
from killb.exceptions import KillBApiError


class Faker:
    """
        Simulates a ramp's cash-in and cash-out. Sandbox only: on a production client every method raises
        KillBApiError before any request.
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def _assert_sandbox(self):
        if self.api_requests.environment != "SANDBOX":
            raise KillBApiError("Faker is available in the sandbox only")

    def cash_in(self, ramp_id: str) -> None:
        """
            Simulates the cash-in of a ramp.
        """
        self._assert_sandbox()
        return self.api_requests.request(method="POST", endpoint="faker/cash-in", json={"rampId": ramp_id})

    def cash_out(self, ramp_id: str) -> None:
        """
            Simulates the cash-out of a ramp.
        """
        self._assert_sandbox()
        return self.api_requests.request(method="POST", endpoint="faker/cash-out", json={"rampId": ramp_id})
