import json
from pathlib import Path

from langchain_core.documents import Document


def load_data():
    data_path = Path(__file__).resolve().parent.parent / "data" / "yokai_database.json"
    with data_path.open("r", encoding="utf-8") as yokai_file:
        data = json.load(yokai_file)

    docs = []
    for yokai in data:
        text = (
            f"Name: {yokai['name']}\n"
            f"Rank: {yokai['rank']}\n"
            f"Tribe: {yokai['tribe']}\n"
            f"Favorite Food: {yokai['favorite_food']}\n"
            f"Abilities: {yokai['abilities']}\n"
            f"Description: {yokai['description']}"
        )
        docs.append(
            Document(
                page_content=text,
                metadata={
                    "name": yokai["name"],
                    "rank": yokai["rank"],
                    "tribe": yokai["tribe"],
                    "favorite_food": yokai["favorite_food"],
                    "abilities": yokai["abilities"],
                    "description": yokai["description"],
                },
            )
        )

    return docs