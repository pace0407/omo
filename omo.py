# import os 
# banner="welcome to the band name generator"
# print((f"'*****' {banner} '*****'"))
# print("what's the name of the city you grew up in?")
# name_of_city= input()
# print("what's your pet's name?: ")
# pet_name=input()
# print(f"your band name is:{name_of_city}" +' '+ f"{pet_name}")
# print(type("welcome to the band generator".upper))
# name_co=str(len(input()))
# print("your name is "+name_co+" letters")
# name='favour'
# my_class='university'
# print(f'my name is {name}, and my class is {my_class}')

# num1=int(input())
# num2=int(input())
# result=int (num1 * num2)

# if result!=15:
#     print('omo we go again')
# elif result>=15:
#     print("you've entered the wrong value")
# else:None  


import streamlit as st
st.write("Hello World".upper())
x=st.text_input("what is your name")
st.write(f"Your name is {x}".lower())
y=st.text_input("What is your age")
st.write(f"Your age is {y}".strip())
when_its_clicked=st.button("Submit")
