# Notes

- Added search() to jobfeed/feed.py.
- Added server.py: FastAPI app exposing "GET /jobs?city=&q=&fresher=" returning JSON sorted newest first, plus a health checkpoint.
- Implemented the backend server in FastAPI (with uvicorn), keeping the same JSON contract.
- Nothing broke along the way; changes are straightforward. Nothing was thrown away.
