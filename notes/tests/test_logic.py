from http import HTTPStatus
from django.contrib.auth import get_user_model
from .common import (BaseTestCase, ADD_URL, SUCCESS_URL,
                     EDIT_URL, DELETE_URL)
from notes.models import Note


User = get_user_model()


class TestCommentCreation(BaseTestCase):

    def test_anonymous_user_cant_create_comment(self):
        self.client.post(ADD_URL, data=self.form_data)
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, self.start_notes_count)

    def test_user_can_create_comment_and_same_slug(self):
        response = self.auth_client.post(ADD_URL, data=self.form_data)
        self.assertRedirects(response, f'{SUCCESS_URL}')
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, self.start_notes_count + 1)
        self.auth_client.post(ADD_URL, data=self.form_test_same_slug)
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, self.start_notes_count + 1)
        note = Note.objects.last()
        self.assertEqual(note.text, self.form_data['text'])
        self.assertEqual(note.title, self.form_data['title'])
        self.assertEqual(note.slug, self.form_data['slug'])
        self.assertEqual(note.author, self.form_data['author'])

    def test_create_without_slug(self):
        start_notes_count = Note.objects.count()
        self.auth_client.post(ADD_URL, data=self.form_test_without_slug)
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, start_notes_count + 1)
        note = Note.objects.last()
        self.assertIsNotNone(note.slug)


class TestCommentEditDelete(BaseTestCase):

    def test_author_can_delete_note(self):
        response = self.auth_client.delete(DELETE_URL)
        self.assertRedirects(response, SUCCESS_URL)
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, self.start_notes_count - 1)

    def test_user_cant_delete_note_of_another_user(self):
        response = self.reader_client.delete(DELETE_URL)
        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
        notes_count = Note.objects.count()
        self.assertEqual(notes_count, self.start_notes_count)

    def test_author_can_edit_note(self):
        response = self.auth_client.post(EDIT_URL,
                                         data=self.new_form_data)
        self.assertRedirects(response, SUCCESS_URL)
        self.note.refresh_from_db()
        self.assertEqual(self.note.text, self.new_form_data['text'])

    def test_user_cant_edit_note_of_another_user(self):
        response = self.reader_client.post(EDIT_URL,
                                           data=self.new_form_data)
        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
        self.note.refresh_from_db()
        self.assertEqual(self.note.text, self.form_data['text'])
