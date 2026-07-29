from  fastapi import FastAPI

uday = FastAPI()

@uday.get("/")

def read_root():
	return {"Do you think it works ?"}
