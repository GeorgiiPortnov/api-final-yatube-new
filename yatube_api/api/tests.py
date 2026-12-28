from django.test import TestCase

from posts.models import User


class UserModelTest(TestCase):
    def test_user_created(self):
        user = User.objects.create_user(
            username='testuser',
            password='testpassword',
        )
        self.assertEqual(user.username, 'testuser')
