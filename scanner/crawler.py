import requests

from bs4 import BeautifulSoup

from urllib.parse import urljoin


class WebCrawler:

    def __init__(self, url):

        self.url = url

        self.links = []

        self.forms = []


    def crawl(self):

        try:

            response = requests.get(

                self.url,

                timeout=10

            )

            soup = BeautifulSoup(

                response.text,

                "lxml"

            )

            # ---------------------
            # Extract Links
            # ---------------------

            for link in soup.find_all("a"):

                href = link.get("href")

                if href:

                    absolute = urljoin(

                        self.url,

                        href

                    )

                    self.links.append(

                        absolute

                    )

            # ---------------------
            # Extract Forms
            # ---------------------

            self.forms = soup.find_all("form")

            return {

                "status": response.status_code,

                "links": self.links,

                "forms": len(self.forms)

            }

        except Exception as e:

            return {

                "status": "Error",

                "error": str(e)

            }