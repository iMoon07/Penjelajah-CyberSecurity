import requests

base_url = "https://0ac200db04dce6c88bf566e00056004f.web-security-academy.net/"
cookies = {"session": "DofqjuYa751bNiXtjdEGpyjmy0dG3JSt"}

for karakter in open("delimiters.txt").read().splitlines():
    r = requests.get(base_url + "/my-account" + karakter + "abc", cookies=cookies)
    print(karakter, r.status_code)
