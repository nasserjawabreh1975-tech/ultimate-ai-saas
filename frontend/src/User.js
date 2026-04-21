import React, { useState } from "react";
import API from "./api/api";

export default function User() {
  const [input, setInput] = useState("");
  const [result, setResult] = useState(null);

  const send = async () => {
    const res = await API.post("/run", { input }, {
      headers: { user: "demo" }
    });
    setResult(res.data);
  };

  return (
    <div style={{padding:20}}>
      <h1>User Panel</h1>

      <textarea
        value={input}
        onChange={e => setInput(e.target.value)}
        rows={5}
        cols={50}
      />

      <br/><br/>
      <button onClick={send}>Run</button>

      <pre>{JSON.stringify(result, null, 2)}</pre>
    </div>
  );
}
