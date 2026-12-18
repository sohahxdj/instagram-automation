import { lazy, Suspense } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./styles.css";

// ?shot renders only the 3D scene on a transparent page (used to export mockup images).
const Scene = lazy(() => import("./Scene.jsx"));
const shot = new URLSearchParams(location.search).has("shot");
if (shot) document.documentElement.classList.add("shot");
const bg = new URLSearchParams(location.search).get("bg");
if (bg) document.documentElement.style.setProperty("background", "#" + bg, "important");
createRoot(document.getElementById("root")).render(
  shot ? <div style={{ width: "100vw", height: "100vh" }}><Suspense fallback={null}><Scene /></Suspense></div> : <App />
);
