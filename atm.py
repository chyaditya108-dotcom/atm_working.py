print('Welcome to Adi bank')
name = input("Enter your name to continue")
current_balance = 10000
print('Menu')
print('1. check balance')
print('2. deposit money')
print('3. withdraw money')
print('4. exit')
choice = int(input('please choose one of the above option'))
while choice <= 0:
    print('kindly choose option between 1-4')
    choice == int(input('please choose one of the above option'))
while choice >5:
    print('kindly choose option between 1-4')
    choice = int(input('please choose one of the above option'))
if choice == 1:
    print('your current balance is 10000 rupees')
    exit()
if choice == 2:
    print('enter the amount to be deposit')
    deposit_amount = int(input('enter the amount to be deposit'))
    while deposit_amount == 0:
        print('please enter a valid amount to deposit')
        deposit_amount = int(input('enter the amount to be deposit'))
    while deposit_amount < 0:
        print('please enter a valid amount')
        deposit_amount = int(input('enter the amount to deposit'))
    new_balance = int(current_balance + deposit_amount)
    print(new_balance)
    exit()
if choice == 3:
    print('enter value')
    withdrawal_amount = int(input('enter value'))
    while withdrawal_amount <= 0:
        print('please eneter a valid value')
        withdrawal_amount = int(input('enter value'))
    while withdrawal_amount > current_balance:
        print('please enter a valid value')
        withdrawal_amount = int(input('enter value'))
    balance_left = int(current_balance - withdrawal_amount)
    print(balance_left)
    exit()
if choice == 4:
    print('have a nice day visit again')
    exit()
                            
    
