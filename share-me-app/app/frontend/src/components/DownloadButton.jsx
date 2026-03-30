import React from "react";

function DownloadButton({ onClick, label = "Download" }) {
  return (
    <button type="button" className="download-button" onClick={onClick}>
      {label}
    </button>
  );
}

export default DownloadButton;
