import { useEffect, useState } from "react";

function App() {
  const [notifications, setNotifications] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/notifications")
      .then((res) => res.json())
      .then((data) => setNotifications(data))
      .catch((err) => console.log(err));
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Notification List</h1>

      {notifications.map((notification, index) => (
        <div
          key={index}
          style={{
            border: "1px solid gray",
            padding: "10px",
            margin: "10px",
            borderRadius: "5px",
          }}
        >
          <h3>{notification.Type}</h3>
          <p>
            <b>ID:</b> {notification.ID}
          </p>
          <p>
            <b>Message:</b> {notification.Message}
          </p>
          <p>
            <b>Time:</b> {notification.timestamp}
          </p>
        </div>
      ))}
    </div>
  );
}

export default App;