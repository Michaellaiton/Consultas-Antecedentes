import { useState } from "react";
import Home from "./pages/Home";
import Formulario from "./components/FormularioConsulta";
import PoliciaPDF from "./pages/PoliciaPDF";

export default function App() {
    const [view, setView] = useState("home");

    return (
        <>
            {view === "home" && <Home setView={setView} />}
            {view === "form" && <Formulario setView={setView} />}
            {view === "pdf" && <PoliciaPDF setView={setView} />}
        </>
    );
}
