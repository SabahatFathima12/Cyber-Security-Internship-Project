import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


class FormAnalyzer:

    def __init__(self, url):
        self.url = url

    def analyze(self):

        try:

            response = requests.get(
                self.url,
                timeout=10
            )

            soup = BeautifulSoup(
                response.text,
                "lxml"
            )

            forms = soup.find_all("form")

            results = []

            for index, form in enumerate(forms, start=1):

                method = form.get("method", "GET").upper()

                action = form.get("action", "")

                action_url = urljoin(
                    self.url,
                    action
                )

                inputs = form.find_all("input")

                input_count = len(inputs)

                password_fields = 0

                csrf_found = False

                for field in inputs:

                    field_type = field.get("type", "text").lower()

                    field_name = field.get("name", "").lower()

                    if field_type == "password":
                        password_fields += 1

                    if "csrf" in field_name or "token" in field_name:
                        csrf_found = True

                results.append({

                    "form": index,

                    "method": method,

                    "action": action_url,

                    "inputs": input_count,

                    "password_fields": password_fields,

                    "csrf_token": csrf_found

                })

            return results

        except Exception as e:

            return [

                {

                    "error": str(e)

                }

            ]