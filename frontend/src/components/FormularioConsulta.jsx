import React, { useState } from "react";
import axios from "axios";

const Formulario = () => {
  const [nombre, setNombre] = useState("");
  const [cedula, setCedula] = useState("");
  const [usuarioInfo, setUsuarioInfo] = useState(null);
  const [resultados, setResultados] = useState({});

  const [consultasSeleccionadas, setConsultasSeleccionadas] = useState({
    contraloria: false,
    procuraduria: false,
    policia: false,
    personeria: false,
    ofac: false,
  });

  const handleCheckbox = (e) => {
    setConsultasSeleccionadas({
      ...consultasSeleccionadas,
      [e.target.name]: e.target.checked,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const consultasActivas = Object.keys(consultasSeleccionadas).filter(
      (key) => consultasSeleccionadas[key]
    );

    if (!nombre || !cedula) {
      alert("Por favor completa todos los campos.");
      return;
    }

    if (consultasActivas.length === 0) {
      alert("Selecciona al menos una consulta.");
      return;
    }

    const payload = { nombre, cedula, consultas: consultasActivas };

    try {
      const response = await axios.post("http://localhost:8000/consultar", payload);


      setUsuarioInfo(response.data.usuario);

      setResultados((prev) => ({ ...prev, ...response.data.fuentes }));

      Object.entries(response.data.fuentes).forEach(([fuente, resultado]) => {
        if (resultado.tiene_antecedentes) {
          alert(`❌ Tienes antecedentes en ${fuente.toUpperCase()}`);
        } else {
          alert(`✔ No tienes antecedentes en ${fuente.toUpperCase()}`);
        }
      });
    } catch (error) {
      console.error("Error:", error);
      alert("❌ Error al realizar la consulta.");
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>Consulta de Antecedentes</h1>

      <form onSubmit={handleSubmit} style={{ marginBottom: "30px" }}>
        <div style={{ marginBottom: "10px" }}>
          <label>Nombre completo:</label>
          <input
            type="text"
            value={nombre}
            onChange={(e) => setNombre(e.target.value)}
            style={{ marginLeft: "10px" }}
          />
        </div>

        <div style={{ marginBottom: "10px" }}>
          <label>Cédula:</label>
          <input
            type="text"
            value={cedula}
            onChange={(e) => setCedula(e.target.value)}
            style={{ marginLeft: "10px" }}
          />
        </div>

        <h3>Seleccione consultas a realizar</h3>
        {Object.keys(consultasSeleccionadas).map((key) => (
          <div key={key}>
            <input
              type="checkbox"
              name={key}
              checked={consultasSeleccionadas[key]}
              onChange={handleCheckbox}
            />
            <label style={{ marginLeft: "5px" }}>
              {key.charAt(0).toUpperCase() + key.slice(1)}
            </label>
          </div>
        ))}

        <button type="submit" style={{ marginTop: "10px" }}>Consultar</button>
      </form>

      {usuarioInfo && (
        <div>
          <h2>Resultados acumulativos</h2>
          <div style={{ display: "flex", flexWrap: "wrap", gap: "15px" }}>
            {Object.entries(resultados).map(([fuente, data]) => (
              <div
                key={fuente}
                style={{
                  border: "1px solid #ccc",
                  borderRadius: "8px",
                  padding: "10px",
                  minWidth: "200px",
                  backgroundColor: data.tiene_antecedentes ? "#ffe6e6" : "#e6ffe6"
                }}
              >
                <h3>{fuente.toUpperCase()}</h3>
                <p><strong>OK:</strong> {data.ok.toString()}</p>
                <p>
                  <strong>Antecedentes:</strong>{" "}
                  {data.tiene_antecedentes ? "Sí" : "No"}
                </p>
                <p><strong>Mensaje:</strong> {data.mensaje}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default Formulario;
