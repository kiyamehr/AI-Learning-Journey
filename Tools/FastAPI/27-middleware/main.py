from fastapi import FastAPI, Request
import time

app = FastAPI()


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    # middleware starts
    start_time = time.perf_counter()

    # middleware stops

    # ? Application runs & end point executes & returns a response
    response = await call_next(request)

    # middleware starts again
    process_time = time.perf_counter() - start_time
    
    # add process time to the header returned by the endpoint
    response.headers["X-Process-Time"] = str(process_time)
    
    return response
