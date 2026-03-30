import React from "react";

function ProfileCard({ name = "User", bio = "Bio not set" }) {
  return (
    <div className="profile-card">
      <h3>{name}</h3>
      <p>{bio}</p>
    </div>
  );
}

export default ProfileCard;
