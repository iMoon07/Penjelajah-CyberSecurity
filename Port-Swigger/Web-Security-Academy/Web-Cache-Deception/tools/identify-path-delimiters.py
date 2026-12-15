import requests

base_url = "https://0ab0002c03b35ba480339eed00510077.web-security-academy.net/"
cookies = {"session": "FsXPLrBlVLW5s2Dq1IOeWIdjt9FRX5GU"}

for karakter in open("delimiters.txt").read().splitlines():
    r = requests.get(base_url + "/my-account" + karakter + "abc", cookies=cookies)
    print(karakter, r.status_code)
