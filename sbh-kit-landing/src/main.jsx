import { lazy, Suspense } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./styles.css";

// Export modes (used to render mockup images, not shown to visitors):
//   ?shot              -> hero 3D scene alone on a transparent page
//   ?studio=<scene>    -> product-photo studio scene (see Studio.jsx)
//   &bg=<hex>          -> optional solid page background
const q = new URLSearchParams(location.search);
const Scene = lazy(() => import("./Scene.jsx"));
const Studio = lazy(() => import("./Studio.jsx"));
const shot = q.has("shot"), studio = q.get("studio");
if (shot || studio) document.documentElement.classList.add("shot");
if (q.get("bg")) document.documentElement.style.setProperty("background", "#" + q.get("bg"), "important");

const full = (el) => <div style={{ width: "100vw", height: "100vh" }}><Suspense fallback={null}>{el}</Suspense></div>;
createRoot(document.getElementById("root")).render(
  studio ? full(<Studio name={studio} />) : shot ? full(<Scene />) : <App />
);
