
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Task


class TaskFlowTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword123!'
        )

        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

    # Test 1: Task list page loads
    def test_task_list_page_loads(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)

    # Test 2: User can create a task
    def test_task_creation(self):
        self.client.post(
            reverse('task_create'),
            {
                'title': 'Test Task',
                'description': 'Testing task creation',
                'priority': 'High',
                'status': 'Pending',
                'due_date': '2026-12-31',
            }
        )

        self.assertTrue(
            Task.objects.filter(
                user=self.user,
                title='Test Task'
            ).exists()
        )

    # Test 3: User can update a task
    def test_task_update(self):
        task = Task.objects.create(
            user=self.user,
            title='Old Task',
            description='Old description',
            priority='Low',
            status='Pending',
            due_date='2026-12-31'
        )

        self.client.post(
            reverse('task_update', args=[task.pk]),
            {
                'title': 'Updated Task',
                'description': 'Updated description',
                'priority': 'High',
                'status': 'In Progress',
                'due_date': '2026-12-31',
            }
        )

        task.refresh_from_db()

        self.assertEqual(task.title, 'Updated Task')
        self.assertEqual(task.priority, 'High')

    # Test 4: User can only see their own tasks
    def test_user_can_only_see_own_tasks(self):
        other_user = User.objects.create_user(
            username='otheruser',
            password='OtherPassword123!'
        )

        Task.objects.create(
            user=other_user,
            title='Private Task',
            description='This belongs to another user',
            priority='High',
            status='Pending',
            due_date='2026-12-31'
        )

        response = self.client.get(reverse('task_list'))
        self.assertNotContains(response, 'Private Task')

    # Test 5: User can delete their own task
    def test_task_deletion(self):
        task = Task.objects.create(
            user=self.user,
            title='Task to Delete',
            description='This task will be deleted',
            priority='Medium',
            status='Pending',
            due_date='2026-12-31'
        )

        self.client.post(
            reverse('task_delete', args=[task.pk])
        )

        self.assertFalse(
            Task.objects.filter(pk=task.pk).exists()
        )

    # Test 6: User cannot edit another user's task
    def test_user_cannot_edit_other_users_task(self):
        other_user = User.objects.create_user(
            username='otheruser',
            password='OtherPassword123!'
        )

        task = Task.objects.create(
            user=other_user,
            title='Other User Task',
            description='Private task',
            priority='High',
            status='Pending',
            due_date='2026-12-31'
        )

        response = self.client.post(
            reverse('task_update', args=[task.pk]),
            {
                'title': 'Hacked Task',
                'description': 'Unauthorized edit',
                'priority': 'Low',
                'status': 'Completed',
                'due_date': '2026-12-31',
            }
        )

        task.refresh_from_db()

        self.assertEqual(response.status_code, 404)
        self.assertEqual(task.title, 'Other User Task')

    # Test 7: User cannot delete another user's task
    def test_user_cannot_delete_other_users_task(self):
        other_user = User.objects.create_user(
            username='otheruser',
            password='OtherPassword123!'
        )

        task = Task.objects.create(
            user=other_user,
            title='Protected Task',
            description='This task belongs to another user',
            priority='High',
            status='Pending',
            due_date='2026-12-31'
        )

        response = self.client.post(
            reverse('task_delete', args=[task.pk])
        )

        task.refresh_from_db()

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Task.objects.filter(pk=task.pk).exists()
        )
