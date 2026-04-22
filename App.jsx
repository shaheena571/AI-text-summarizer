import React, { useState } from "react";
import axios from "axios";

function App() {
  const [text, setText] = useState("");
  const [summary, setSummary] = useState("");
  const [ratio, setRatio] = useState(0.3);
  const [keySentences, setKeySentences] = useState([]);

  const handleSummarize = async () => {
    if (!text) return;

    try {
      const res = await axios.post("http://127.0.0.1:5000/summarize", {
        text: text,
        ratio: ratio,
      });

      setSummary(res.data.summary);
      setKeySentences(res.data.key_sentences);
    } catch (err) {
      console.error("Error:", err);
      alert("Backend not running!");
    }
  };

  return (
    <div className="container">
      <h1>AI Text Summarizer</h1>

      <textarea
        placeholder="Paste your text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <div className="controls">
        <label>Summary Length: {Math.round(ratio * 100)}%</label>
        <input
          type="range"
          min="0.1"
          max="0.9"
          step="0.1"
          value={ratio}
          onChange={(e) => setRatio(parseFloat(e.target.value))}
        />
      </div>

      <button onClick={handleSummarize}>Summarize</button>

      <h2>Summary</h2>
      <p>{summary}</p>

      <h2>Key Sentences</h2>
      <ul>
        {keySentences.map((s, i) => (
          <li key={i}>{s}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;