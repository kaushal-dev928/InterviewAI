import VideoPreview from "./components/VideoPreview";
import LiveInterviewRoom from "./components/LiveInterviewRoom";

function App() {
  return (
    <div>
      <h1>InterviewAI</h1>

      <section>
        <h2>Camera & Microphone Test</h2>
        <VideoPreview />
      </section>

      <hr />

      <section>
        <LiveInterviewRoom />
      </section>
    </div>
  );
}

export default App;