import React from "react";

function NotesCord({ title = "Untitled", body = "No content" }) {
  return (
    <article className="notes-cord">
      <h2>{title}</h2>
      <p>{body}</p>
    </article>
  );
}

export default NotesCord;
