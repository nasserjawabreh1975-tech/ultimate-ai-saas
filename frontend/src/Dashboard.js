import React, { useEffect, useState } from "react";
import API from "./api/api";
import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

export default function Dashboard() {
  const [data, setData] = useState(null);

  useEffect(() => {
    API.get("/admin").then(res => setData(res.data));
  }, []);

  if (!data) return <div>Loading...</div>;

  const users = data.users.map(u => ({
    name: u[0],
    usage: u[1]
  }));

  return (
    <div style={{padding:20}}>
      <h1>Admin Dashboard</h1>
      <h2>Revenue: ${data.revenue}</h2>

      <BarChart width={500} height={300} data={users}>
        <XAxis dataKey="name"/>
        <YAxis/>
        <Tooltip/>
        <Bar dataKey="usage"/>
      </BarChart>
    </div>
  );
}
