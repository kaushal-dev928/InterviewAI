
import { AccessToken } from "livekit-server-sdk";
import { env } from "../config/env.js";

export const generateLiveKitToken = async ({
  identity,
  roomName,
}) => {
  if (!env.LIVEKIT_API_KEY || !env.LIVEKIT_API_SECRET) {
    throw new Error("LiveKit API credentials are not configured");
  }

  if (!env.LIVEKIT_URL) {
    throw new Error("LiveKit URL is not configured");
  }

  if (!identity || !roomName) {
    throw new Error("Identity and room name are required");
  }

  const token = new AccessToken(
    env.LIVEKIT_API_KEY,
    env.LIVEKIT_API_SECRET,
    {
      identity,
      ttl: "1h",
    }
  );

  token.addGrant({
    roomJoin: true,
    room: roomName,
    canPublish: true,
    canSubscribe: true,
    canPublishData: true,
  });

  return await token.toJwt();
};
