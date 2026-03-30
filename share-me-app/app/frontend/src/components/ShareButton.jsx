import React from "react";

function ShareButton({ onShare, label = "Share" }) {
  return (
    <button type="button" className="share-button" onClick={onShare}>
      {label}
    </button>
  );
}

export default ShareButton;
