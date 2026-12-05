import asyncio

async def fetch_data():
    print("Fetching data...")

    await asyncio.sleep(3)

    print("Data fetched successfully!")

async def main():
    print("Program Started")

    await fetch_data()

    print("Program Completed")

asyncio.run(main())