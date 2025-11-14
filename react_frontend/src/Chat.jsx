import React, { useState } from "react";
import axios from "axios";

export default function Chat() {
  const [message, setMessage] = useState("");
  const [history, setHistory] = useState([]);

  async function sendMessage() {
    if (!message.trim()) return;
    const userMsg = { role: "user", text: message };
    setHistory(prev => [...prev, userMsg]);
    setMessage("");
    try {
      const res = await axios.post("http://localhost:8000/chat", { message });
      const reply = res.data.reply;
      setHistory(prev => [...prev, { role: "bot", text: reply }]);
    } catch (e) {
      setHistory(prev => [...prev, { role: "bot", text: "Error contacting server" }]);
    }
  }

  return (
    <div style={{padding:20}}>
      <h2>Logistics Chat Demo</h2>
      <div style={{border:'1px solid #ddd', padding:10, height:300, overflow:'auto'}}>
        {history.map((m, i) => (
          <div key={i} style={{textAlign: m.role === "user" ? "right" : "left", margin: 6}}>
            <b>{m.role === "user" ? "You" : "Bot"}:</b> {m.text}
          </div>
        ))}
      </div>
      <div style={{marginTop:10}}>
        <input value={message} onChange={e=>setMessage(e.target.value)} style={{width:'70%'}}/>
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}
