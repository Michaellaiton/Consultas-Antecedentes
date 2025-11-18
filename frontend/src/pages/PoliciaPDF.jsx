import { useState } from "react";

export default function PoliciaPDF({ setView }) {
    const [resultado, setResultado] = useState(null);

    const subir = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append("file", file);

        const res = await fetch("http://127.0.0.1:8000/policia/pdf", {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        setResultado(data);
    };

    return (
        <div style={{ padding: 40 }}>
            <button onClick={() => setView("home")}>⬅ Volver</button>

            <h2>Subir PDF de Antecedentes Policía</h2>

            <input type="file" accept="application/pdf" onChange={subir} />

            {resultado && (
                <pre style={{ background: "#eee", padding: 20, marginTop: 20 }}>
                    {JSON.stringify(resultado, null, 2)}
                </pre>
            )}
        </div>
    );
}
