function SystemHealth() {
  const healthItems = [
    { label: "API Status", value: "Online" },
    { label: "FAISS Index", value: "Ready" },
    { label: "CLIP Model", value: "Loaded" },
    { label: "Storage", value: "Healthy" },
  ];

  return (
    <div className="system-health-card">
      <h3>System Health</h3>

      {healthItems.map((item, index) => (
        <div className="health-row" key={index}>
          <span>{item.label}</span>
          <strong>{item.value}</strong>
        </div>
      ))}
    </div>
  );
}

export default SystemHealth;