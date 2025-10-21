# uvicorn app.main:app --reload

# from .routers import items, auth    ---->>> Cuando no usamos SQLite (base de datos son dict)
from .routers_sql import items, auth, ai
from fastapi import FastAPI

from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import Request


app = FastAPI(
    title="OpenGenServe",
    version="0.0.1",
    description="API mínima para arrancar FastAPI sin servicios externos.",
)

@app.get("/")
def root():
    return {"app": "OpenGenServe", 
            "step": 1, 
            "status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


''' ------------------------------------------------------------------------------------------------------------------------
                      Esos bloques definen manejadores globales de errores en FastAPI 
                      para que todas las respuestas de error sigan el mismo formato JSON:
'''
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    
    if isinstance(exc.detail, dict):
        code = exc.detail.get("code", f"HTTP_{exc.status_code}")
        message = exc.detail.get("message", str(exc.detail))
    else:
        code = f"HTTP_{exc.status_code}"
        message = str(exc.detail)
    return JSONResponse(status_code=exc.status_code, content={"code": code, "message": message})


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
     # Une mensajes en una línea legible
    msgs = "; ".join(err.get("msg", "Validation error") for err in exc.errors())
    return JSONResponse(status_code=422, content={"code": "VALIDATION_ERROR", "message": msgs})

''' ------------------------------------------------------------------------------------------------------------------------
                     Estos bloques son para cuando no usamos una BBDD externa y lo guardamos todo en un dict

'''


# Aquí enchufas la planta "auth" al edificio
#app.include_router(auth.router)
# Aquí enchufas la planta "items" al edificio
#app.include_router(items.router)


''' ------------------------------------------------------------------------------------------------------------------------
                                 AHORA VAMOS A USAR SQLite

'''




# Aquí enchufas la planta "auth" al edificio
app.include_router(auth.router)
# Aquí enchufas la planta "items" al edificio
app.include_router(items.router)

app.include_router(ai.router)