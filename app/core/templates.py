from fastapi.templating import Jinja2Templates
from datetime import datetime

templates = Jinja2Templates(directory="templates")
templates.env.globals["now"] = datetime.now
templates.env.globals["get_flashed_messages"] = lambda request: getattr(request.state, "flash_messages", [])