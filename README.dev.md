Developer startup (Windows)

1) Start backend stack (Mongo + backend):

   docker-compose up -d --build

2) Verify backend is healthy:

   Open http://localhost:8001/docs in a browser

3) Start frontend (PowerShell):

   cd frontend
   npm install
   set "REACT_APP_BACKEND_URL=http://localhost:8001" && npm start

Notes:
- A `.env` is present in `frontend/.env` with `REACT_APP_BACKEND_URL` configured to `http://localhost:8001`.
- Use `docker-compose down` to stop services.
- See `scripts/start-all.ps1` and `scripts/stop-all.ps1` for one-command start/stop on Windows PowerShell.
