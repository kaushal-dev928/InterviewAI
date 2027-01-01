import { useState } from "react";
import {
  LiveKitRoom,
  VideoConference,
} from "@livekit/components-react";
import "@livekit/components-styles";

const LiveInterviewRoom = () => {
  const [token, setToken] = useState("");
  const [serverUrl, setServerUrl] = useState("");
  const [connected, setConnected] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const joinRoom = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(
        "http://localhost:5000/api/v1/livekit/token",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            identity: "candidate-kaushal",
            roomName: "interview-room-001",
          }),
        }
      );

      const result = await response.json();

      if (!response.ok || !result.success) {
        throw new Error(result.message || "Failed to generate token");
      }

      // LiveKit Cloud WebSocket URL
      const liveKitUrl = import.meta.env.VITE_LIVEKIT_URL;

      if (!liveKitUrl) {
        throw new Error("LiveKit URL is not configured in frontend .env");
      }

      setToken(result.data.token);
      setServerUrl(liveKitUrl);
      setConnected(true);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (connected) {
    return (
      <LiveKitRoom
        token={token}
        serverUrl={serverUrl}
        connect={true}
        video={true}
        audio={true}
        onDisconnected={() => setConnected(false)}
        style={{ height: "80vh" }}
      >
        <VideoConference />
      </LiveKitRoom>
    );
  }

  return (
    <div>
      <h2>AI Interview Room</h2>

      <button onClick={joinRoom} disabled={loading}>
        {loading ? "Connecting..." : "Join Interview"}
      </button>

      {error && <p style={{ color: "red" }}>{error}</p>}
    </div>
  );
};

export default LiveInterviewRoom;