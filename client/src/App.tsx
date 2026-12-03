import ChatGrid from "./components/ChatGrid";
import QuestionForm from "./components/QuestionForm";
import { useAskQuestion } from "./hooks/useAskQuestion";

function App() {
  const { messages, askQuestion, error } = useAskQuestion();

  return (
    <div className="page">
      <h1>Neighbourhood Tool Library</h1>
      <ChatGrid messages={messages} />
      <QuestionForm askQuestion={askQuestion} />
      <p>{!error ? "" : error}</p>
    </div>
  );
}

export default App;
