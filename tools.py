from crewai_tools import SerperDevTool
try:
    from crewai_tools import BaseTool
except ImportError:
    from crewai.tools import BaseTool
from dotenv import load_dotenv
import os
import requests
import json
from typing import Type
from pydantic import BaseModel, Field

load_dotenv()

search_tool = SerperDevTool(api_key=os.getenv("SERPER_API_KEY"))

class ImageSearchToolInput(BaseModel):
    query: str = Field(..., description="The query to search images for.")

class ImageSearchTool(BaseTool):
    name: str = "Image Search Tool"
    description: str = "Search for images of a specific destination or attraction. Returns a list of image URLs and titles."
    args_schema: Type[BaseModel] = ImageSearchToolInput

    def _run(self, query: str) -> str:
        url = "https://google.serper.dev/images"
        payload = json.dumps({
            "q": query,
            "num": 3  # Request 3 images
        })
        headers = {
            'X-API-KEY': os.getenv("SERPER_API_KEY"),
            'Content-Type': 'application/json'
        }

        try:
            response = requests.request("POST", url, headers=headers, data=payload)
            response.raise_for_status()
            results = response.json()
            
            images = []
            if "images" in results:
                for img in results["images"]:
                    images.append(f"![{img.get('title', 'Image')}]({img['imageUrl']})")
            
            return "\n".join(images)
        except Exception as e:
            return f"Error searching for images: {e}"

image_search_tool = ImageSearchTool()