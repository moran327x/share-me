import React from "react";

function NotificationIcon({ count = 0 }) {
  return (
    <div className="notification-icon" aria-label="notifications">
      🔔 {count > 0 ? count : ""}
    </div>
  );
}

export default NotificationIcon;
