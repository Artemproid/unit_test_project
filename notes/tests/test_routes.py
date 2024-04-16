from http import HTTPStatus
from django.contrib.auth import get_user_model
from .common import (BaseTestCase, EDIT_URL, DELETE_URL,
                     SUCCESS_URL, ADD_URL, LOGIN_URL,
                     LIST_URL, slug, SIGNUP_URL, LOGOUT_URL,
                     HOME_URL, DETAIL_URL)

User = get_user_model()


class TestRoutes(BaseTestCase):

    def test_pages_availability(self):
        parameters = (
            (HOME_URL, None, None, HTTPStatus.OK),
            (LOGIN_URL, None, None, HTTPStatus.OK),
            (LOGOUT_URL, None, None, HTTPStatus.OK),
            (SIGNUP_URL, None, None, HTTPStatus.OK),
            (LIST_URL, None, self.author, HTTPStatus.OK),
            (ADD_URL, None, self.author, HTTPStatus.OK),
            (SUCCESS_URL, None, self.author, HTTPStatus.OK),
            (EDIT_URL, slug, self.author, HTTPStatus.OK),
            (EDIT_URL, slug, self.reader, HTTPStatus.NOT_FOUND),
            (DELETE_URL, slug, self.author, HTTPStatus.OK),
            (DELETE_URL, slug,
             self.reader, HTTPStatus.NOT_FOUND),
        )

        for url, args, user, status, in parameters:
            if user is not None:
                self.client.force_login(user)
            with self.subTest(url=url, user=user):
                response = self.client.get(url)
                self.assertEqual(response.status_code, status)

    def test_redirect_for_anonymous_client(self):
        for url in (EDIT_URL,
                    DELETE_URL,
                    DETAIL_URL,
                    LIST_URL):
            with self.subTest(url=url):
                redirect_url = f'{LOGIN_URL}?next={url}'
                response = self.client.get(url)
                self.assertRedirects(response, redirect_url)
