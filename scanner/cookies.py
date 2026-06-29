import requests


class CookieAnalyzer:

    def __init__(self, url):
        self.url = url

    def analyze(self):

        findings = []

        try:

            response = requests.get(
                self.url,
                timeout=10
            )

            cookies = response.cookies

            if len(cookies) == 0:

                findings.append({

                    "name": "No Cookies",

                    "severity": "Info",

                    "message": "Website does not set cookies."

                })

                return findings

            for cookie in cookies:

                secure = cookie.secure

                rest = cookie._rest

                httponly = "HttpOnly" in rest

                samesite = rest.get("SameSite")

                findings.append({

                    "cookie": cookie.name,

                    "secure": secure,

                    "httponly": httponly,

                    "samesite": samesite if samesite else "Missing"

                })

            return findings

        except Exception as e:

            return [

                {

                    "error": str(e)

                }

            ]