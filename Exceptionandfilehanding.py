'''try:
    a=10
    b=0
    print(a/b)
except Exception as e:
    print("Error: An exception error occured",e)
'''

'''
File handling

with open("filename","r") as variable_name:
     logic

without WITH
file = open("filename","r")
file.read()
file.close()
'''
with open("sample.txt","w") as file:
    content='''
    This is a sample content file 
    '''
    file.write(content)

with open("sample.txt","r") as file:
    content = file.read()
content