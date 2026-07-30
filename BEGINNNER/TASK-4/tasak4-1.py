h = float ( input ( " enter the height in meters"))
kg = int ( input( " enter the wweight in  kilogram"))
bmi = kg /(h*2)
print(bmi)
if bmi>=30:
    print ( " obesity " )
elif bmi>=25 && bmi <=29:
    print ( " overweight ")
elif bmi>=18.5 && bmi<=25:
    print( " normal " )
else:
    print ( " underweight " )
    
