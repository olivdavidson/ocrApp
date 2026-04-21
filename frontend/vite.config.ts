export default {
  server: {
    proxy: {
      "/forms": "http://localhost:8000",
      "/validation": "http://localhost:8000",
      "/export": "http://localhost:8000"
    }
  }
}