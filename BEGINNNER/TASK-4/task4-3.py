Australia=["sydney","melbourne","brisbane","perth"]
UAE=["dubai","abu dhabi","sharjah","ajman"]
India=["mumbai","bangalore","chennai","delhi"]
city1=input("enter the city1 name : ")
city2=input("enter the city2 name : ")
if city1 in Australia and city2 in Australia:
    print(city1,"and",city2," both cities are in Australia")
elif city1 in UAE and city2 in UAE:
    print(city1,"and",city2," both are in UAE")
elif city1 in India and city2 in India:
    print(city1,"and",city2," both are in India")
else:
    print ("they don't belong to same country")
