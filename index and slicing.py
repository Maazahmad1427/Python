# indexing to find the index of a string

str="my name is maaz ahmad"
ch=str[3:15]
print(ch)


#just single word
str2="maazahmad"
ch=str2[0]
print(ch)
print(str2[1])




#slicing 
str="maazahmad"
print(str[1:8])
print (str[0:4])
print(str[4: ]) #here if we miss the ending index then it will automatically print upto last indx

#string capitalyze small replace find count
str="kabalswat"
print(str.endswith("at")) #checking the last letters true or false
print(str.capitalize()) #first letter caapital
print(str.replace("swat", "pukhtoonkhwa" )) #replaced swat
print(str.find("s")) #find the letters
print(str.count("pukhtoonkhwa")) 

