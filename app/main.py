from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.middleware.timing import timing_middleware
from app.routers import auth, chefs, recipes, ingredients

app = FastAPI(
    title="KitchenAPI",
    description="API RESTful para gestionar chefs, recetas e ingredientes",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(timing_middleware)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(chefs.router, prefix="/chefs", tags=["chefs"])
app.include_router(recipes.router, prefix="/recipes", tags=["recipes"])
app.include_router(ingredients.router, prefix="/ingredients", tags=["ingredients"])


@app.get("/")
async def root():
    return {"message": "KitchenAPI is running"}
