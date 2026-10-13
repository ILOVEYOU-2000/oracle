#to dreate a program which opens and reades another program:
Fetch=("test_program.py")
# Fetch=input("ENTER THE EXACT NAME OF THE FILE YOU WANT TO ME TO FETCH: ")
users_code=open(Fetch)
x=users_code.read()
# print(x)
splitted_lines=x.split("\n")
number_of_lines=len(splitted_lines)
# print(number_of_lines)
print("==================")
print("  ORACLE REPORT")
print("==================")
print("file fetched: ",Fetch)
print("lines detected: ",number_of_lines)
# TO FIND “What programming constructs are present in this file?”

# if "if" in x:
#     I= True
#     print("if loop: ",I)
# else:
#     I=False
#     print("if loop: ",I)
# if "while" in x:
#     W=True
#     print("while loop: ",W)
# else:
#     W=False
#     print("while loop: ",W)
# if "for i in" in x:
#     f= True
#     print("for loop: ",f)
# else:
#     f=False
#     print("for loop: ",f)
import ast
tree=ast.parse(x)
# print(tree)
s=ast.dump(tree)
# print(s)
while_count=0
if_count=0
for_count=0
def_count=0
from_import_count=0
regular_import_count=0

for node in ast.walk(tree):
#     print(type(node))
  if isinstance(node,ast.While):
     while_count+=1
  
  
  if isinstance(node,ast.If):
     if_count+=1
  
  
  if isinstance(node,ast.For):
     for_count+=1


  if isinstance(node,ast.FunctionDef):
     def_count+=1

  if isinstance(node,ast.ImportFrom):
     from_import_count+=1

  if isinstance(node,ast.Import):
     regular_import_count+=1
  
print("while loop detected:",while_count)
print("if loop detected:",if_count)
print("for loop detected:",for_count)
print("def function found:",def_count)
print("from imports found",from_import_count)
print("regular imports found",regular_import_count)
