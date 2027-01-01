import express from "express";
import cors from "cors";
import helmet from "helmet";
import morgan from "morgan";
import liveKitRoutes from "./routes/livekit.routes.js";

const app = express();

app.use(helmet());

app.use(
  cors({
    origin: process.env.FRONTEND_URL || "http://localhost:5173",
    credentials: true,
  })
);

app.use(express.json({ limit: "10mb" }));
app.use(express.urlencoded({ extended: true }));

app.use(morgan("dev"));

// Health check API
app.get("/api/v1/health", (req, res) => {
  return res.status(200).json({
    success: true,
    message: "InterviewAI API is running",
    timestamp: new Date().toISOString(),
  });
});

// LiveKit routes
app.use("/api/v1/livekit", liveKitRoutes);

// 404 handler
app.use((req, res) => {
  return res.status(404).json({
    success: false,
    message: "API route not found",
  });
});

// Global error handler
app.use((err, req, res, next) => {
  console.error("Server Error:", err);

  return res.status(err.status || 500).json({
    success: false,
    message:
      process.env.NODE_ENV === "production"
        ? "Internal server error"
        : err.message,
  });
});

export default app;