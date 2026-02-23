import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file || !jobDescription) {
      alert("Please upload resume and enter job description");
      return;
    }

    const formData = new FormData();
    formData.append("resume_file", file);
    formData.append("job_description", jobDescription);

    try {
      setLoading(true);
      const response = await axios.post(
        "http://127.0.0.1:8000/api/analyze/",
        formData
      );
      setResult(response.data);
      setLoading(false);
    } catch (error) {
      alert("Error analyzing resume");
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>AI Resume Analyzer</h1>

        <form onSubmit={handleSubmit}>
          <label>Upload Resume</label>
          <input
            type="file"
            onChange={(e) => setFile(e.target.files[0])}
          />

          <label>Job Description</label>
          <textarea
            rows="5"
            placeholder="Enter job description..."
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
          />

          <button type="submit">
            {loading ? "Analyzing..." : "Analyze Resume"}
          </button>
        </form>

        {result && (
          <div className="result">
            <h2>Match Score: {result.match_score}%</h2>

            <h3>Missing Skills</h3>
            <ul>
              {result.missing_skills?.map((skill, index) => (
                <li key={index}>{skill}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;