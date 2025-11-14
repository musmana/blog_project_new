from rest_framework.test import APITestCase
from rest_framework import status
from .models import BlogPost

class BlogPostAPITestCase(APITestCase):

    def test_create_blogpost(self):
        data = {'title': 'Test Post', 'content': 'Test content', 'author': 'Author'}
        response = self.client.post('/v1/blogposts/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], 'Test Post')

    def test_get_blogposts(self):
        BlogPost.objects.create(title='Test Post', content='Content', author='Author')
        response = self.client.get('/v1/blogposts/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_update_blogpost(self):
        post = BlogPost.objects.create(title='Old Title', content='Content', author='Author')
        data = {'title': 'Updated Title', 'content': 'Updated Content', 'author': 'Author'}
        response = self.client.put(f'/v1/blogposts/{post.id}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Title')

    def test_delete_blogpost(self):
        post = BlogPost.objects.create(title='To Be Deleted', content='Content', author='Author')
        response = self.client.delete(f'/v1/blogposts/{post.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
