from typing import Any, List, Optional
import time
import asyncio

async def functest(taskname: str):
    print("start:" + taskname)
    await asyncio.sleep(1)
    print("end:" + taskname)
    return taskname
async def main(taskname: str):
    if taskname == "taskmain":
        result_main = await functest(taskname)
    else:
        tasks = []
        for i in range(3):
            tsk = asyncio.create_task(functest(f"task{i}"))
            tasks.append(tsk)
        results = await asyncio.gather(*tasks)
        return results
    return result_main

starttime = time.time()
asyncio.run(main("taskmain"))
res = asyncio.run(main("tasksubprocess"))
endtime = time.time()
print(f"total time: {endtime - starttime:.2f}")
for i in res:
    print(i)
