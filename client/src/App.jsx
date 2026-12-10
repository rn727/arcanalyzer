import "./App.css";
import Form from "./Form.jsx";
import ModeratorView from "./ModeratorView.jsx";

function App() {
  if (window.location.pathname === "/moderator") {
    return <ModeratorView />;
  }

  return <Form />;
}

export default App;