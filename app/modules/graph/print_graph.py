import asyncio

from app.database.session import get_db   # <-- actual name adjust if needed
from app.modules.graph.providers import get_gateway_graph


async def main():
    async for db in get_db():
        graph = get_gateway_graph(db)
        print(graph.get_graph().draw_mermaid())
        break


if __name__ == "__main__":
    asyncio.run(main())