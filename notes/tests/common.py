from django.contrib.auth import get_user_model
from notes.models import Note
from django.test import Client, TestCase
from django.urls import reverse

slug = "X777XX777"
HOME_URL = reverse('notes:home')
LOGIN_URL = reverse('users:login')
LOGOUT_URL = reverse('users:logout')
SIGNUP_URL = reverse('users:signup')
LIST_URL = reverse('notes:list')
ADD_URL = reverse('notes:add')
SUCCESS_URL = reverse('notes:success')
EDIT_URL = reverse('notes:edit', args=('X777XX777',))
DELETE_URL = reverse('notes:delete', args=(slug,))
DETAIL_URL = reverse('notes:detail', args=(slug,))

User = get_user_model()


class BaseTestCase(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create(username='Лев Толстой')
        cls.reader = User.objects.create(username='Илон Маск')
        cls.auth_client = Client()
        cls.auth_client.force_login(cls.author)
        cls.reader_client = Client()
        cls.reader_client.force_login(cls.reader)

        cls.note = Note.objects.create(title='Заголовок',
                                       text='Текст',
                                       slug=slug,
                                       author=cls.author)
        all_notes = [
            Note(title=f'Новость {index}',
                 text='Просто текст.', slug=f'A{index}A', author=cls.author)
            for index in range(11)
        ]
        for index in range(22):
            all_notes.append(
                Note(
                    title=f'Новость {index}',
                    text='Просто текст.',
                    slug=f'X{index}X',
                    author=cls.reader))
        Note.objects.bulk_create(all_notes)
        cls.start_notes_count = Note.objects.count()
        cls.form_data = {
            'title': 'Заголовок',
            'text': 'Текст',
            'slug': 'EEE',
            'author': cls.author
        }
        cls.form_test_same_slug = {
            'title': 'Заголовок1',
            'text': 'Текст1',
            'slug': 'EEE',
            'author': cls.author
        }
        cls.form_test_without_slug = {
            'title': 'Заголовок1',
            'text': 'Текст1',
            'author': cls.author
        }
        cls.new_form_data = {
            'title': 'Заголовок',
            'text': 'Текст111',
            'slug': 'EEE',
            'author': cls.author
        }
