Australia=["sydney","melourne","brisbane","perth"]
UAE=["dubai","abu dhabi","sharjah","ajman"]
India=["mumbai","bangalore","chennai","delhi"]
city = input("enter the city name")
if city in Australia:
    print(city,"is in Australia")
elif city in UAE:
    print(city,"is in UAE")
elif city in India:
    print(city,"is in India")
else:
    print("city not found")
