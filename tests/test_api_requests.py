import unittest
from unittest import mock

from killb.api_requests import ApiRequests
from killb.client import Client


def login_response():
    response = mock.Mock()
    response.status_code = 200
    response.json.return_value = {"accessToken": "token", "expiresIn": 3600}
    return response


def ok_response(body):
    response = mock.Mock()
    response.status_code = 200
    response.ok = True
    response.json.return_value = body
    return response


class BaseUrlTest(unittest.TestCase):
    def test_sandbox_uses_the_public_sandbox_host(self):
        api = ApiRequests(environment="SANDBOX", email="user@example.com", password="secret")
        self.assertEqual(api.get_base_url(), "https://sandbox.killb.app/api/v2")

    def test_production_uses_the_production_host(self):
        api = ApiRequests(environment="PRODUCTION", email="user@example.com", password="secret")
        self.assertEqual(api.get_base_url(), "https://killb.app/api/v2")

    @mock.patch("killb.api_requests.re.post")
    def test_sandbox_login_goes_to_the_sandbox_host(self, post):
        post.return_value = login_response()
        ApiRequests(environment="SANDBOX", email="user@example.com", password="secret").authenticate()
        self.assertEqual(post.call_args.kwargs["url"], "https://sandbox.killb.app/api/v2/auth/login")


class ApiKeyRemovedTest(unittest.TestCase):
    def test_api_requests_rejects_api_key(self):
        with self.assertRaises(TypeError):
            ApiRequests(environment="SANDBOX", email="user@example.com", password="secret", api_key="key")

    def test_client_rejects_api_key(self):
        with self.assertRaises(TypeError):
            Client(environment="SANDBOX", email="user@example.com", password="secret", api_key="key")

    @mock.patch("killb.api_requests.re.request")
    @mock.patch("killb.api_requests.re.post")
    def test_no_request_sends_the_api_key_header(self, post, request):
        post.return_value = login_response()
        request.return_value = ok_response({"id": "1"})

        client = Client(environment="SANDBOX", email="user@example.com", password="secret")
        client.api_requests.request("GET", "users/1")

        sent = [call.kwargs.get("headers") or {} for call in post.call_args_list + request.call_args_list]
        self.assertEqual(len(sent), 2)
        for headers in sent:
            self.assertNotIn("x-api-key", {name.lower() for name in headers})
        self.assertEqual(request.call_args.kwargs["url"], "https://sandbox.killb.app/api/v2/users/1")


if __name__ == "__main__":
    unittest.main()
