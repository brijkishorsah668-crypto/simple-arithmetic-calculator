# arithmetic calcultor :

number1=int(input('enter your first number:'))
number2=int(input('enter your second number:'))
operation=input('what operation you perform(+,-,*,/, ):')
def calculate():
    add = number1+number2
    sub=number1-number2
    multi=number1*number2
    division=number1/number2  
    if operation=='+':
        print('addition:',add)
    elif operation=='-':
        print('subtraction:',sub)
    elif operation=='*':
        print('multiple:',multi)
    elif operation=='/':
        if number1 & number2 !=0:
            print('division:',division)
    else:  
        print('no result')                 
calculate()