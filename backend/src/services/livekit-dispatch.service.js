import { AgentDispatchClient } from "livekit-server-sdk";
import { env } from "../config/env.js";

const liveKitHost = env.LIVEKIT_URL.replace(/^wss:/, "https:");

const dispatchClient = new AgentDispatchClient(
  liveKitHost,
  env.LIVEKIT_API_KEY,
  env.LIVEKIT_API_SECRET
);

export const dispatchInterviewAgent = async (roomName) => {
  return await dispatchClient.createDispatch(
    roomName,
    "interview-agent"
  );
};