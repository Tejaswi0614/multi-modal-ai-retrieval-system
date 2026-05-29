import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
  Cell,
} from "recharts";

function SearchAnalytics() {
  const data = [
    { name: "Text Search", searches: 14, color: "#38bdf8" },
    { name: "Image Search", searches: 8, color: "#a78bfa" },
    { name: "Hybrid Search", searches: 22, color: "#22c55e" },
  ];

  return (
    <div className="analytics-card">
      <div className="analytics-header">
        <h3>Retrieval Analytics Overview</h3>
        <p>Search volume distribution across text, image, and hybrid retrieval</p>
      </div>

      <ResponsiveContainer width="100%" height={310}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="4 4" stroke="rgba(148, 163, 184, 0.18)" />
          <XAxis dataKey="name" stroke="#cbd5e1" />
          <YAxis stroke="#cbd5e1" />
          <Tooltip
            contentStyle={{
              background: "#020617",
              border: "1px solid rgba(148, 163, 184, 0.35)",
              borderRadius: "14px",
              color: "#ffffff",
            }}
          />
          <Bar dataKey="searches" radius={[14, 14, 0, 0]}>
            {data.map((item, index) => (
              <Cell key={index} fill={item.color} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

export default SearchAnalytics;