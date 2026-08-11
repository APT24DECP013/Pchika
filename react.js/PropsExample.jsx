// src/examples/PropsExample.jsx
import React from "react";

function Person(props) {
  return (
    <div>
      <h3 style={{ color: "#f70808" }}>Name: {props.name}</h3>
      <p style={{ color: "#fa0909" }}>Age: {props.age}</p>
    </div>
  );
}

function PropsExample() {
  return <Person name="Nishal" age={18} />;
}

export default PropsExample;