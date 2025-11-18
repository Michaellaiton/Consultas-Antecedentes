export default function Home({ setView }) {
    return (
        <div style={{ padding: 40 }}>
            <h1>Consulta de Antecedentes</h1>

            <button onClick={() => setView("form")}>
                Realizar consulta
            </button>

            <br /><br />

            <button onClick={() => setView("pdf")}>
                Subir PDF de Policía
            </button>
        </div>
    );
}