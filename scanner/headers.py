import requests


class SecurityHeaders:

    def __init__(self, url):
        self.url = url

    def analyze(self):

        try:

            response = requests.get(
                self.url,
                timeout=10
            )

            headers = response.headers

            required_headers = {

                "Content-Security-Policy":
                "High",

                "Strict-Transport-Security":
                "Medium",

                "X-Frame-Options":
                "Medium",

                "X-Content-Type-Options":
                "Low",

                "Referrer-Policy":
                "Low",

                "Permissions-Policy":
                "Low"

            }

            results = []

            for header, severity in required_headers.items():

                if header in headers:

                    results.append({

                        "header": header,

                        "status": "Present",

                        "severity": "None"

                    })

                else:

                    results.append({

                        "header": header,

                        "status": "Missing",

                        "severity": severity

                    })

            return results

        except Exception as e:

            return [{"error": str(e)}]