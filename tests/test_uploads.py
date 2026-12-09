import tempfile
import unittest
from pathlib import Path

from killb.exceptions import KillBApiError
from support import HttpMock, response


class UploadTestCase(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        self.client = self.http.client
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "invoice.pdf"
        self.path.write_bytes(b"file-content")
        self.missing = Path(folder.name) / "missing.pdf"


class RampAndConversionUploadTest(UploadTestCase):
    def uploads(self):
        return {
            "ramps/ramp-1/documents": lambda *args, **kwargs: self.client.Ramps.upload_document("ramp-1", *args,
                                                                                                **kwargs),
            "conversions/conv-1/documents": lambda *args, **kwargs: self.client.Conversions.upload_document(
                "conv-1", *args, **kwargs),
        }

    def test_sends_document_type_and_file_as_multipart(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path):
                self.http.reply(response(201, {"documentType": "INVOICE"}))
                result = upload("INVOICE", b"abc", filename="a.pdf")
                self.assertEqual(self.http.last["method"], "POST")
                self.assertEqual(self.http.path, path)
                self.assertEqual(self.http.last["data"], {"documentType": "INVOICE"})
                self.assertEqual(self.http.last["files"], {"file": ("a.pdf", b"abc")})
                self.assertNotIn("json", self.http.last)
                self.assertNotIn("Content-Type", self.http.last["headers"])
                self.assertEqual(result, {"documentType": "INVOICE"})

    def test_accepts_a_path_bytes_or_an_open_binary_file(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path, input="str path"):
                upload("INVOICE", str(self.path))
                self.assertEqual(self.http.last["files"], {"file": ("invoice.pdf", b"file-content")})
            with self.subTest(path=path, input="Path"):
                upload("INVOICE", self.path)
                self.assertEqual(self.http.last["files"], {"file": ("invoice.pdf", b"file-content")})
            with self.subTest(path=path, input="bytes"):
                upload("INVOICE", b"abc")
                self.assertEqual(self.http.last["files"], {"file": ("document", b"abc")})
            with self.subTest(path=path, input="open file"):
                with open(self.path, "rb") as file:
                    upload("INVOICE", file)
                self.assertEqual(self.http.last["files"], {"file": ("invoice.pdf", b"file-content")})

    def test_missing_path_raises_file_not_found_before_any_request(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path):
                logins = self.http.logins
                with self.assertRaises(FileNotFoundError):
                    upload("INVOICE", self.missing)
                self.http.request.assert_not_called()
                self.assertEqual(self.http.logins, logins)

    def test_unsupported_input_raises_type_error_before_any_request(self):
        for path, upload in self.uploads().items():
            for value in (42, ["a"]):
                with self.subTest(path=path, value=value):
                    with self.assertRaises(TypeError):
                        upload("INVOICE", value)
        self.http.request.assert_not_called()

    def test_text_mode_file_raises_type_error_before_any_request(self):
        with open(self.path, "r") as file:
            with self.assertRaises(TypeError):
                self.client.Ramps.upload_document("ramp-1", "INVOICE", file)
        self.http.request.assert_not_called()

    def test_api_errors_raise_killb_api_error(self):
        self.http.reply(response(404, {"errorCode": "RAMP.0001"}))
        with self.assertRaises(KillBApiError) as raised:
            self.client.Ramps.upload_document("ramp-1", "INVOICE", b"abc")
        self.assertIn("Error: 404", str(raised.exception))


class PersonAndCompanyUploadTest(UploadTestCase):
    def uploads(self):
        return {
            "users/person/document": self.client.User.upload_person_document,
            "users/company/document": self.client.User.upload_company_document,
        }

    def test_sends_fields_and_both_files(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path):
                self.http.reply(response(201, {"ok": True}))
                result = upload("user-1", "PASSPORT", b"front", back_document=self.path, front_filename="front.jpg")
                self.assertEqual(self.http.path, path)
                self.assertEqual(self.http.last["data"], {"userId": "user-1", "documentType": "PASSPORT"})
                self.assertEqual(self.http.last["files"], {
                    "frontDocument": ("front.jpg", b"front"),
                    "backDocument": ("invoice.pdf", b"file-content"),
                })
                self.assertEqual(result, {"ok": True})

    def test_back_filename_and_omitted_back_document(self):
        upload = self.client.User.upload_person_document
        upload("user-1", "PASSPORT", b"front", back_document=b"back", back_filename="back.jpg")
        self.assertEqual(self.http.last["files"]["backDocument"], ("back.jpg", b"back"))
        upload("user-1", "PASSPORT", b"front")
        self.assertEqual(self.http.last["files"], {"frontDocument": ("document", b"front")})

    def test_returns_none_on_an_empty_body(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path):
                self.http.reply(response(201, content=b""))
                self.assertIsNone(upload("user-1", "PASSPORT", b"front"))

    def test_unreadable_back_document_raises_before_any_request(self):
        for path, upload in self.uploads().items():
            with self.subTest(path=path):
                with self.assertRaises(FileNotFoundError):
                    upload("user-1", "PASSPORT", b"front", back_document=self.missing)
                with self.assertRaises(TypeError):
                    upload("user-1", "PASSPORT", 42)
        self.http.request.assert_not_called()


if __name__ == "__main__":
    unittest.main()
