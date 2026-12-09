from typing import Optional

from killb.api_requests import ApiRequests
from killb.types.webhooks import (CreateWebhook, CreateWebhookResponse, GetWebhookResponse, UpdateWebhook,
                                  UpdateWebhookResponse)


class Webhook:
    """
        A class to interact with the Webhook endpoints of the KillB API. A customer has one webhook.

        The Client creates it with its ApiRequests. The first parameter is kept for the webhook secret, so
        signature verification can live in this class too.

        Methods
        -------
        create(data) -> CreateWebhookResponse
        get() -> GetWebhookResponse
        update(data) -> UpdateWebhookResponse
        delete() -> None
    """
    def __init__(self, secret: Optional[str] = None, api_requests: Optional[ApiRequests] = None):
        self.secret = secret
        self.api_requests = api_requests

    def create(self, data: CreateWebhook) -> CreateWebhookResponse:
        """
            Creates the customer's webhook.
        """
        return self.api_requests.request(method="POST", endpoint="webhooks", json=data)

    def get(self) -> GetWebhookResponse:
        """
            Retrieves the customer's webhook.
        """
        return self.api_requests.request(method="GET", endpoint="webhooks")

    def update(self, data: UpdateWebhook) -> UpdateWebhookResponse:
        """
            Edits the customer's webhook.
        """
        return self.api_requests.request(method="PATCH", endpoint="webhooks", json=data)

    def delete(self) -> Optional[dict]:
        """
            Deletes the customer's webhook. Returns None.
        """
        return self.api_requests.request(method="DELETE", endpoint="webhooks")
