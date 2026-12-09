import unittest
from datetime import datetime, timedelta

import requests

from killb.exceptions import AuthenticationError, KillBApiError
from support import HttpMock, response


class LogoutTest(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        self.client = self.http.client

    def logout_calls(self):
        return [call for call in self.http.request.call_args_list if call.kwargs["url"].endswith("/auth/logout")]

    def test_logs_out_with_the_cached_token_and_logs_in_again_on_the_next_call(self):
        self.http.reply(response(201, {"success": True, "message": "Logged out successfully"}), response(200, {}))

        result = self.client.logout()

        self.assertEqual(result, {"success": True, "message": "Logged out successfully"})
        call = self.logout_calls()[0].kwargs
        self.assertEqual(call["method"], "POST")
        self.assertEqual(call["url"], "https://sandbox.killb.app/api/v2/auth/logout")
        self.assertEqual(call["headers"], {"Authorization": "Bearer token-1"})
        self.assertIsNone(self.client.api_requests.access_token)

        logins = self.http.logins
        self.client.Account.list()
        self.assertEqual(self.http.logins, logins + 1)

    def test_drops_the_token_when_the_api_answers_401(self):
        self.http.reply(response(401, {"message": "Unauthorized"}), response(200, {}))

        with self.assertRaises(AuthenticationError):
            self.client.logout()

        self.assertIsNone(self.client.api_requests.access_token)
        logins = self.http.logins
        self.client.Account.list()
        self.assertEqual(self.http.logins, logins + 1)

    def test_drops_the_token_when_the_api_answers_503(self):
        self.http.reply(response(503, {"errorCode": "API_USER.0011"}), response(200, {}))

        with self.assertRaises(KillBApiError) as raised:
            self.client.logout()

        self.assertIn("Error: 503", str(raised.exception))
        logins = self.http.logins
        self.client.Account.list()
        self.assertEqual(self.http.logins, logins + 1)

    def test_drops_the_token_on_a_timeout_or_network_error(self):
        for error in (requests.Timeout("timed out"), requests.ConnectionError("unreachable")):
            with self.subTest(error=type(error).__name__):
                self.client.api_requests.authenticate()
                self.http.reply(error, response(200, {}))

                with self.assertRaises(type(error)):
                    self.client.logout()

                self.assertIsNone(self.client.api_requests.access_token)
                logins = self.http.logins
                self.client.Account.list()
                self.assertEqual(self.http.logins, logins + 1)

    def test_sends_no_request_without_a_token(self):
        self.client.api_requests.access_token = None
        self.client.api_requests.token_expiry = None

        self.assertIsNone(self.client.logout())

        self.http.request.assert_not_called()

    def test_sends_no_request_when_the_token_has_expired(self):
        self.client.api_requests.token_expiry = datetime.now() - timedelta(seconds=1)

        self.assertIsNone(self.client.logout())

        self.http.request.assert_not_called()
        self.assertIsNone(self.client.api_requests.access_token)

    def test_logout_twice_sends_one_request(self):
        self.http.reply(response(201, {"success": True, "message": "ok"}))

        self.client.logout()
        self.assertIsNone(self.client.logout())

        self.assertEqual(len(self.logout_calls()), 1)


if __name__ == "__main__":
    unittest.main()
