import React from "react";

function ProfileBar({ name = "User", email = "user@example.com" }) {
  return (
    <div className="profile-bar">
      <p>{name}</p>
      <small>{email}</small>
    </div>
  );
}

export default ProfileBar;
