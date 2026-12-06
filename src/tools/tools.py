from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from rich import print

from bs4 import BeautifulSoup
import re
from readability import Document
import trafilatura



load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) ->str:
  """ Search the web for recent and relaible information on a topic. Return title, URL, Content."""
  results = tavily.search(query=query, max_results= 5)
  out = []

  for r in results['results']:
    out.append(
      f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][: 300]}\n"
    )

  return "\n-----\n".join(out) 



#SCRAP CONTENT FROM URL



@tool
def scrape_data(url):
    """Scrap the clean readable content from url.
  use multiple extression for better realiablity."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        # Send request
        #Fatch page

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract page title
        title = soup.title.get_text(strip=True) if soup.title else ""

        # Extract all headings
        headings = [
            h.get_text(strip=True)
            for h in soup.find_all(["h1", "h2", "h3"])
        ]

        # Extract all paragraphs
        paragraphs = [
            p.get_text(strip=True)
            for p in soup.find_all("p")
        ]

        # Extract all links
        links = [
            {
                "text": a.get_text(strip=True),
                "url": a.get("href")
            }
            for a in soup.find_all("a", href=True)
        ]

        content =  f"""
Website URL: {url}

Page Title:
{title} 

Headings:
{', '.join(headings)} ': '

Paragraph Content:
{', '.join(paragraphs)}


"""
        return content[: 5000]

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


# Example usage

