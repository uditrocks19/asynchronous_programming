# tasks
import asyncio
import time 

async def fetch_data(id:int, delay: int):
    print(f"couroutine {id} fetching data")
    await asyncio.sleep(delay)
    return {"id" : id, "data": f"data for {id}"}

async def main():
    # create tasks for running couroutines concurrentl
    task1 = asyncio.create_task(fetch_data(1, 2))
    task2 = asyncio.create_task(fetch_data(2, 3))
    task3 = asyncio.create_task(fetch_data(3, 1))

    res1 = await task1
    res2 = await task2
    res3 = await task3
    print(res1, res2, res3)

start = time.time()
asyncio.run(main())
end = time.time()
print(f"Execution time: {end - start} seconds")