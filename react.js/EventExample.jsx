// src/examples/EventExample.jsx
import React from "react";

function EventExample() {
  function handleClick() {
    alert("Button clicked!");
  }

  return (
    <button
      onClick={handleClick}
      style={{
        padding: "6px 12px",
        fontSize: "16px",
        borderRadius: "4px",
        border: "none",
        backgroundColor: "#59f0ff",
        color: "#0a0000",
        cursor: "pointer",
      }}
    >
      Click Me
    </button>
  );
}

export default EventExample;