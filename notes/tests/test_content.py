from django.contrib.auth import get_user_model
from django.urls import reverse
from .common import BaseTestCase
from notes.forms import NoteForm


User = get_user_model()


class TestListPage(BaseTestCase):
    LIST_URL = reverse('notes:list')

    def test_news_count(self):
        for user, count in ((self.author, 12), (self.reader, 22)):
            with self.subTest(user=user, count=count):
                self.client.force_login(user)
                response = self.client.get(self.LIST_URL)
                object_list = response.context['object_list']
                notes_count = object_list.count()
                self.assertEqual(notes_count, count)

    def test_authorized_client_has_form(self):
        user = self.author
        self.client.force_login(user)
        response = self.client.get(reverse('notes:add'))
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], NoteForm)
