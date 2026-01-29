# Here are your Instructions

## Quick start (Docker)

Start the backend and database services with Docker Compose (requires Docker):

```bash
docker-compose up --build
```

- Backend will be available at: http://localhost:8000
- API docs: http://localhost:8000/docs
- Mongo Express (DB UI): http://localhost:8081

Map POIs & Weather 🔧

- The application now includes a map feature that can show nearby Points of Interest (hotels, restaurants, cafes, etc.) via OpenStreetMap's Overpass API and weather/alerts via OpenWeatherMap.
- To enable weather alerts, set an OpenWeather API key in your environment (example in Docker Compose):

```yaml
backend:
  environment:
    OPENWEATHER_API_KEY: "your_openweather_api_key_here"
```

- New backend endpoints:
  - `GET /api/pois?lat=<lat>&lon=<lon>&radius=<meters>&types=restaurant|hotel|cafe` — returns nearby POIs from OpenStreetMap.
  - `GET /api/weather?lat=<lat>&lon=<lon>` — returns current weather and any alerts for the specified location (requires API key).

To stop and remove containers run:

```bash
docker-compose down
```

