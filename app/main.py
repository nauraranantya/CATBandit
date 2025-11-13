# app/main.py
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from app.core.templates import templates
from app.core.database import SessionLocal

# Routers
from app.api.routes_user import router as user_router
from app.api.routes_admin import router as admin_router
from app.api.routes_eval import router as eval_router

app = FastAPI(title="Adaptive Evaluation API")

# Session middleware (replace secret_key in production with env var)
app.add_middleware(SessionMiddleware, secret_key="supersecretkey123")

# Serve static files folder at /static
app.mount("/static", StaticFiles(directory="static"), name="static")

# CORS (adjust allow_origins for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates.env.globals['now'] = datetime.now

# Flash helper and middleware to expose flash messages to templates
def flash(request: Request, message: str):
    if "flash" not in request.session:
        request.session["flash"] = []
    request.session["flash"].append(message)

@app.middleware("http")
async def flash_middleware(request: Request, call_next):
    response = await call_next(request)
    if "flash" in request.session:
        request.state.flash_messages = request.session.pop("flash")
    else:
        request.state.flash_messages = []
    return response

@app.middleware("http")
async def db_session_middleware(request: Request, call_next):
    response = None
    try:
        request.state.db = SessionLocal()
        response = await call_next(request)
    finally:
        request.state.db.close()
    return response

# expose a Jinja global function get_flashed_messages(request)
templates.env.globals["get_flashed_messages"] = lambda request: getattr(request.state, "flash_messages", [])

# Include routers (order doesn't matter; user/admin are top-level, eval prefixed with /api)
app.include_router(eval_router, prefix="/api", tags=["Evaluation"])
app.include_router(user_router, tags=["User"])
app.include_router(admin_router, tags=["Admin"])


# Root: render base.html (base template likely contains static footer / navbar)
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    # pass session explicitly (templates use "session" variable)
    session_data = dict(request.session)
    return templates.TemplateResponse("login.html", {"request": request, "session": session_data})

@app.post("/", response_class=HTMLResponse)
async def root_post_redirect():
    # Redirect to the actual login handler
    return RedirectResponse(url="/login", status_code=307)