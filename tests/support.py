import json
from unittest import mock

from killb.client import Client


def response(status=200, body=None, content=None):
    reply = mock.Mock()
    reply.status_code = status
    reply.ok = 200 <= status < 400
    reply.json.return_value = body
    if content is None:
        content = b"" if body is None else json.dumps(body).encode()
    reply.content = content
    reply.text = content.decode() if isinstance(content, bytes) else str(content)
    return reply


def login_response(expires_in=3600):
    return response(201, {"accessToken": "token-1", "expiresIn": expires_in})


class HttpMock:
    """Patches requests in killb.api_requests and records what the SDK sends."""

    def __init__(self, test_case, environment="SANDBOX"):
        post_patch = mock.patch("killb.api_requests.re.post")
        request_patch = mock.patch("killb.api_requests.re.request")
        self.post = post_patch.start()
        self.request = request_patch.start()
        test_case.addCleanup(post_patch.stop)
        test_case.addCleanup(request_patch.stop)
        self.post.return_value = login_response()
        self.request.return_value = response(200, {})
        self.client = Client(environment=environment, email="user@example.com", password="secret")

    def reply(self, *replies):
        self.request.side_effect = list(replies)

    @property
    def last(self):
        return self.request.call_args.kwargs

    @property
    def path(self):
        return self.last["url"].split("/api/v2/", 1)[1]

    @property
    def logins(self):
        return self.post.call_count
