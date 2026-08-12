# String Formmating
from pyscript import display, document

first_name = 'Julia '
last_name = 'Hadji Gapor'
age = 14
height = 160.02
list = ['Korea', 'France', 'Japan']
student_type = True
dict_sample = {'color' : 'blue', 'car_brand' : 'BMW', 'shoe_size' : '7', 'best_friend' : 'Mj and Cha'}
favorite_fruits = {'rambutan', 'mango', 'dragonfruit', 'muscat', 'papaya'}


display(f'Hello! My name is {first_name} {last_name}. I am currently {age} years old. My height is {height} cm. Someday, I would like to visit these countries {list}. This is my first school year in OBMC since I just transferred. {student_type} Some fun facts about me are {dict_sample} and these are my favorite fruits {favorite_fruits}', target='#result')