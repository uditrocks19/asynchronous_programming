# use of gather no need to manually define create_task
import asyncio
import time 

async def fetch_data(id:int, delay: int):
    print(f"couroutine {id} fetching data")
    await asyncio.sleep(delay)
    return {"id" : id, "data": f"data for {id}"}

async def main():
    results = await asyncio.gather(fetch_data(1, 2), fetch_data(2, 3), fetch_data(3, 1))
    for result in results:
        print(result)

asyncio.run(main())

# gather is not good at error handling and it's not going
# to cancel other tasks if one fails