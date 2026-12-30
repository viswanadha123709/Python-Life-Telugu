import math
from django.shortcuts import render


OPERATIONS = [
    ('add', '+', 'Add'),
    ('sub', '−', 'Subtract'),
    ('mul', '×', 'Multiply'),
    ('div', '÷', 'Divide'),
]


def home(request):
    num1 = ''
    num2 = ''
    operation = ''
    symbol = ''
    result = None
    error = None

    if request.method == 'POST':
        num1 = request.POST.get('num1', '').strip()
        num2 = request.POST.get('num2', '').strip()
        operation = request.POST.get('operation', '')

        try:
            a = float(num1)
            b = float(num2)

            if not (math.isfinite(a) and math.isfinite(b)):
                error = 'Please enter valid finite numbers.'
            elif operation == 'add':
                result = a + b
                symbol = '+'
            elif operation == 'sub':
                result = a - b
                symbol = '−'
            elif operation == 'mul':
                result = a * b
                symbol = '×'
            elif operation == 'div':
                if b == 0:
                    error = 'Cannot divide by zero!'
                else:
                    result = a / b
                    symbol = '÷'
            else:
                error = 'Please select a valid operation.'

            # Clean up display for whole numbers and floating-point artifacts
            if result is not None:
                if not math.isfinite(result):
                    error = 'Result is too large to display.'
                    result = None
                elif result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 6)

        except ValueError:
            error = 'Please enter valid numbers in both fields.'

    context = {
        'num1': num1,
        'num2': num2,
        'operation': operation,
        'symbol': symbol,
        'result': result,
        'error': error,
        'operations': OPERATIONS,
    }
    return render(request, 'calculator/calculator.html', context)
