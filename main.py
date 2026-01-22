from pyscript import display, document

def julias_answer(e):
    document.getElementById('output').innerHTML = ' '

    response = document.getElementById('input1').value

    if response == 'Yes':
        display(f'Keane will be her Valentine', target='output')

    elif response == 'No':
        display(f'Keane will be hearbroken and relapse', target='output')

    elif response == 'Maybe':
        display(f'Try again Keane!', target='output') 

    else:
        display(f'Invalid Input',target='output') 

def students_classification(e):
    document.getElementById('result').innerHTML = ' '
    classification = float(document.getElementById('number1').value)

    if classification >= 95:
        display(f'Bergamo 1', target='result')

    elif classification >= 90:
        display(f'Bergamo 2', target='result')

    elif classification >= 85: 
        display(f'Bergamo 3', target='result') 

    elif classification >= 80:
        display(f'Perugia 1',target='result') 

    elif classification >= 75:
        display(f'Perugia 2', target='result')  

    else:
        display(f'Vut are you doing beta why arent you passing', target='result')           