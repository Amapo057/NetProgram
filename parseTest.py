from urllib import request

response = request.urlopen("http://www.scnu.ac.kr")
print('response: ', response)
print('url: ', response.geturl())
headers = response.info()
print("date: ", headers['date'])
