
import express from "express";
import { generateLiveKitToken } from "../services/livekit.service.js";
import { dispatchInterviewAgent } from "../services/livekit-dispatch.service.js";

const router = express.Router();

router.post("/token", async (req, res, next) => {
  try {
    const { identity, roomName } = req.body;

    // Validate request
    if (
      typeof identity !== "string" ||
      typeof roomName !== "string" ||
      !identity.trim() ||
      !roomName.trim()
    ) {
      return res.status(400).json({
        success: false,
        message: "Identity and room name are required",
      });
    }

    if (identity.length > 128 || roomName.length > 128) {
      return res.status(400).json({
        success: false,
        message: "Identity and room name must not exceed 128 characters",
      });
    }

    const cleanIdentity = identity.trim();
    const cleanRoomName = roomName.trim();

    // Generate candidate token
    const token = await generateLiveKitToken({
      identity: cleanIdentity,
      roomName: cleanRoomName,
    });

    // Dispatch AI interviewer
    const dispatch = await dispatchInterviewAgent(cleanRoomName);

    return res.status(200).json({
      success: true,
      message: "LiveKit token generated and AI agent dispatched successfully",
      data: {
        token,
        dispatch,
      },
    });
  } catch (error) {
    next(error);
  }
});

export default router;
