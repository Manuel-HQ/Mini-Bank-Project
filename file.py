#!/usr/bin/env python3
# -*- coding:utf-8 -*-
'''
A python program that simulates a simple bank account system

Author: Emmanuel Zoryiku
Date: 9th September,2025
file name: file.py

'''

class Bank_Account:
    def __init__ (self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        
    def deposite (self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{self.owner} deposited an amonut of {amount} cedis. Current Balance is {self.balance} cedis")
        
        else:
            print("Invalid Input. Deposit amount must be greater than zero.")   
            
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"{self.owner} withdrew {amount} cedis. Current Balance: {self.balance} cedis")

    def check_balance(self):
        print(f"Your current balance is {self.balance} cedis")
                
def main ():
    print("\nWELCOME TO EMMANUEL'S MINI BANK\n")  
    print("-------------------------------------\n")   
    
    name = input("Enter your name: ")
    account = Bank_Account(name)
    
    while True:
        try:
            print("\nOffers Available:")
            print("1. Deposite")
            print("2. Withdrawal")
            print("3. Check balance")
            print("4. Quit")
            
            choice = input("\n Enter a choice: ")
            
            if choice in ('1', 'Deposite'):
                amount = int(input("Enter amount to deposite: "))
                account.deposite(amount)
                
            elif choice in ('2', 'Withdrawal'):
                amount = int(input("Enter the amount to withdraw"))
                account.withdraw(amount)
                
            elif choice in ('3', 'Check balance'):
                account.check_balance()
            elif choice in ('4', 'Quit'):
                print  ("Goodbye")
                break  
            
            
        except ValueError:
            print("\nInvalid input . try again\n")
            
if __name__ == '__main__':
    main()            
                       
        
                
