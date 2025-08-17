import asyncio

async def fetch_data(id: int, delay: int):
    print(f"Coroutine {id} fetching data")
    await asyncio.sleep(delay)
    if id == 2:  # simulate error
        raise RuntimeError(f"Task {id} failed!")
    return {"id": id, "data": f"data for {id}"}

async def main():
    tasks = [asyncio.create_task(fetch_data(i, i)) for i in [1, 2, 3]]
    try:
        results = await asyncio.gather(*tasks)
        print("All results:", results)
    except Exception as e:
        print("Error:", e)
        for t in tasks:
            if not t.done():
                t.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)  # wait for cancellation

asyncio.run(main())
