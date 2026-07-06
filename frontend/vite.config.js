import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The built SPA is served by FastAPI from frontend/dist. During development the
// Vite dev server proxies /api to the backend so there is no CORS to configure.
export default defineConfig({
  plugins: [react()],
  build: {
    outDir: "dist",
  },
  server: {
    proxy: {
      "/api": "http://127.0.0.1:8000",
    },
  },
});
