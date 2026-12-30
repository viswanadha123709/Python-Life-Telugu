from django.test import TestCase
from django.urls import reverse


class CalculatorViewTests(TestCase):
    def setUp(self):
        self.url = reverse('home')

    def test_get_renders_calculator_page(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'calculator/calculator.html')
        self.assertContains(response, 'Basic Calculator')

    def test_addition(self):
        response = self.client.post(self.url, {'num1': '10', 'num2': '5', 'operation': 'add'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['result'], 15)
        self.assertContains(response, '15')

    def test_subtraction_zero_result(self):
        response = self.client.post(self.url, {'num1': '7', 'num2': '7', 'operation': 'sub'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['result'], 0)
        self.assertContains(response, 'result-box')

    def test_multiplication(self):
        response = self.client.post(self.url, {'num1': '2.5', 'num2': '4', 'operation': 'mul'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['result'], 10)

    def test_division(self):
        response = self.client.post(self.url, {'num1': '10', 'num2': '4', 'operation': 'div'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['result'], 2.5)

    def test_division_by_zero(self):
        response = self.client.post(self.url, {'num1': '10', 'num2': '0', 'operation': 'div'})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context['result'])
        self.assertContains(response, 'Cannot divide by zero!')

    def test_invalid_number_input(self):
        response = self.client.post(self.url, {'num1': 'abc', 'num2': '5', 'operation': 'add'})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context['result'])
        self.assertContains(response, 'Please enter valid numbers in both fields.')

    def test_invalid_operation(self):
        response = self.client.post(self.url, {'num1': '10', 'num2': '5', 'operation': 'mod'})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context['result'])
        self.assertContains(response, 'Please select a valid operation.')

    def test_no_javascript_in_template(self):
        response = self.client.get(self.url)
        self.assertNotContains(response, '<script', html=False)
