import { BrowserRouter, Route, Routes } from "react-router-dom";
import "./App.css";
import NavMenu from "./ui/NavMenu";
import Home from "./pages/Home";
import LandPage from "./pages/LandPage";
import Notes from "./pages/Notes";
import Profile from "./pages/Profile";
import Comment from "./pages/Comment";
import News from "./pages/News";
import SignIn from "./pages/SignIn";
import SignUp from "./pages/SignUp";

function App() {
  return (
    <BrowserRouter>
      <div className="app-shell">
        <NavMenu />

        <main className="app-content">
          <Routes>
            <Route path="/" element={<LandPage />} />
            <Route path="/home" element={<Home />} />
            <Route path="/notes" element={<Notes />} />
            <Route path="/profile" element={<Profile />} />
            <Route path="/comment" element={<Comment />} />
            <Route path="/news" element={<News />} />
            <Route path="/signin" element={<SignIn />} />
            <Route path="/signup" element={<SignUp />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;
