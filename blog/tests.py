import os

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from . import models


class ArticleListTest(TestCase):
    def test_article_list_access(self):
        res = self.client.get('/blog/')
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'blog/index.html')

    def test_article_list_ajax(self):
        res = self.client.get('/blog/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'blog/article_list.html')


class ArticleModelTest(TestCase):
    def setUp(self):
        with open('media/articles/wp11074172-764966302.jpg', 'rb') as img:
            raw_img = img.read()
        self.test_category = models.Category.objects.create(name='Test category')
        self.test_tag = models.Tag.objects.create(name='Test tag')

        self.article = models.Article.objects.create(
            title='Test',
            banner=SimpleUploadedFile(
                name='test_image.jpeg',
                content=raw_img,
                content_type='image/jpeg',
            ),
            content='Test content',
        )
        self.article.categories.add(self.test_category)
        self.article.tags.add(self.test_tag)
        return super().setUp()

    def test_create_article(self):
        self.assertEqual(self.article.title, 'Test')
        self.assertEqual(self.article.content, 'Test content')
        self.assertIn(self.test_category, self.article.categories.all())
        self.assertIn(self.test_tag, self.article.tags.all())
        self.assertEqual(self.article.status, 'draft')

    def test_str(self):
        self.assertEqual(str(self.article), 'Test')

    def tearDown(self) -> None:
        os.remove(self.article.banner.path)
        return super().tearDown()
