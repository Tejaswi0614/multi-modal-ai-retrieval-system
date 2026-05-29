function ActivityFeed({ activities }) {
  return (
    <div className="activity-card">
      <h3>Activity Feed</h3>

      {activities.length === 0 ? (
        <p className="activity-empty">No activity yet.</p>
      ) : (
        activities.map((item, index) => (
          <div className="activity-item" key={index}>
            <span>{item.action}</span>
            <small>{item.time}</small>
          </div>
        ))
      )}
    </div>
  );
}

export default ActivityFeed;