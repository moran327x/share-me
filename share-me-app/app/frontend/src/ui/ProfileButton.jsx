import React from "react";

function ProfileButton({ onClick }) {
  return (
    <button type="button" className="profile-button" onClick={onClick}>
      Profile
    </button>
  );
}

export default ProfileButton;
