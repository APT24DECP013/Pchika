// src/examples/ListExample.jsx
import React from "react";

function ListExample() {
  const items = ["BMW", "BENTLEY", "PAGANI"];
  return (
    <ul style={{ color: "#f11e1e", fontSize: "18px" }}>
      {items.map((item, index) => (
        <li key={index}>{item}</li>
      ))}
    </ul>
  );
}

export default ListExample;