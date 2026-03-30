import React from "react";

function Profile() {
  return (
    <div className="profile">
      <div className="personalInformation">
        <h1>Profile</h1>
        <h3>User Information</h3>
        <p>Name: John Doe</p>
        <p>Email: john.doe@example.com</p>
        <h3>Shared Notes</h3>
      </div>
      <div className="servedNotes">
        <p>Note 1: Meeting Notes</p>
      </div>
    </div>
  );
}

export default Profile;
