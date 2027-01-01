
import { useEffect, useRef, useState } from "react";

function VideoPreview() {
  const videoRef = useRef(null);
  const [stream, setStream] = useState(null);
  const [error, setError] = useState("");

  const startCamera = async () => {
    try {
      setError("");

      const mediaStream =
        await navigator.mediaDevices.getUserMedia({
          video: true,
          audio: true,
        });

      videoRef.current.srcObject = mediaStream;
      setStream(mediaStream);
    } catch (err) {
      console.error("Media access error:", err);
      setError("Camera or microphone access denied.");
    }
  };

  const stopCamera = () => {
    if (stream) {
      stream.getTracks().forEach((track) => track.stop());
      setStream(null);
    }

    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  };

  useEffect(() => {
    return () => {
      stream?.getTracks().forEach((track) => track.stop());
    };
  }, [stream]);

  return (
    <div>
      <h2>Interview Camera Preview</h2>

      <video
        ref={videoRef}
        autoPlay
        playsInline
        muted
        width="500"
      />

      <div>
        <button onClick={startCamera} disabled={!!stream}>
          Start Camera
        </button>

        <button onClick={stopCamera} disabled={!stream}>
          Stop Camera
        </button>
      </div>

      {error && <p>{error}</p>}
    </div>
  );
}

export default VideoPreview;
