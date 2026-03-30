import React from "react";

function LikeButton({ onLike, likes = 0 }) {
  return (
    <button type="button" className="like-button" onClick={onLike}>
      👍 Like ({likes})
    </button>
  );
}

export default LikeButton;
