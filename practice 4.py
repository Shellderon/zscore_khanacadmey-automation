import numpy as np 
from bs4 import BeautifulSoup
import requests

print("input variables")
#values defined 
mean=float(input("m: "))
std=float(input("std: "))
x_variable=float(input("x: "))
#calculation
z_score= (x_variable-mean)/std 
#printing  
print(f"{z_score:.2f}") 

#redefining
strng=str(round(z_score,3))
left=strng[:4]
right=strng[4:5]