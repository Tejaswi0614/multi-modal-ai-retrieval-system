import { useEffect, useState } from "react";
import api from "./services/api";
import SearchAnalytics from "./components/SearchAnalytics";
import SystemHealth from "./components/SystemHealth";
import ActivityFeed from "./components/ActivityFeed";
import "./App.css";

function App() {
  const [textForm, setTextForm] = useState({
    title: "",
    content: "",
    category: "general",
  });

  const [imageFile, setImageFile] = useState(null);
  const [query, setQuery] = useState("");
  const [searchType, setSearchType] = useState("hybrid");
  const [topK, setTopK] = useState(5);
  const [results, setResults] = useState([]);
  const [metrics, setMetrics] = useState(null);
  const [message, setMessage] = useState("");
  const [uploadNotice, setUploadNotice] = useState("");
  const [latency, setLatency] = useState(null);
  const [loading, setLoading] = useState(false);
  const [searchHistory, setSearchHistory] = useState([]);
  const [totalSearches, setTotalSearches] = useState(0);
  const [activities, setActivities] = useState([]);
  const [indexing, setIndexing] = useState(false);
  const [indexProgress, setIndexProgress] = useState(0);

  const addActivity = (action) => {
    setActivities((old) => [
      {
        action,
        time: new Date().toLocaleTimeString(),
      },
      ...old.slice(0, 6),
    ]);
  };

  const loadMetrics = async () => {
    try {
      const response = await api.get("/metrics");
      setMetrics(response.data);
    } catch {
      setMessage("Backend is not connected. Please start FastAPI.");
    }
  };

  useEffect(() => {
    loadMetrics();
  }, []);

  const uploadText = async () => {
    if (!textForm.title || !textForm.content) {
      setUploadNotice("Please enter document title and content.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post("/upload/text", textForm);

      setUploadNotice(response.data.message);
      setTextForm({
        title: "",
        content: "",
        category: "general",
      });

      addActivity("Text document uploaded");
      loadMetrics();
    } catch {
      setUploadNotice("Text upload failed.");
    } finally {
      setLoading(false);
    }
  };

  const uploadImage = async () => {
    if (!imageFile) {
      setUploadNotice("Please select an image.");
      return;
    }

    const formData = new FormData();
    formData.append("file", imageFile);

    try {
      setLoading(true);

      const response = await api.post("/upload/image", formData);

      setUploadNotice(response.data.message);
      setImageFile(null);

      addActivity("Image uploaded");
      loadMetrics();
    } catch {
      setUploadNotice("Image upload failed.");
    } finally {
      setLoading(false);
    }
  };

  const buildIndex = async () => {
    let progressTimer;

    try {
      setLoading(true);
      setIndexing(true);
      setIndexProgress(0);
      setUploadNotice("Building FAISS index. Please wait...");

      let progress = 0;

      progressTimer = setInterval(() => {
        progress += Math.floor(Math.random() * 8) + 3;

        if (progress >= 95) {
          progress = 95;
        }

        setIndexProgress(progress);
      }, 600);

      const response = await api.post("/index/build");

      clearInterval(progressTimer);

      setIndexProgress(100);
      setUploadNotice(response.data.message);
      addActivity("FAISS vector index rebuilt");
      loadMetrics();

      setTimeout(() => {
        setIndexing(false);
        setIndexProgress(0);
      }, 1200);
    } catch {
      if (progressTimer) {
        clearInterval(progressTimer);
      }

      setUploadNotice("Index build failed.");
      setIndexing(false);
      setIndexProgress(0);
    } finally {
      setLoading(false);
    }
  };

  const runSearch = async () => {
    if (!query.trim()) {
      setMessage("Please enter a search query.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post(`/search/${searchType}`, {
        query,
        top_k: Number(topK),
      });

      const searchResults = response.data.results || [];

      setResults(searchResults);
      setLatency(response.data.latency_ms || null);
      setMessage(response.data.message || `${response.data.search_type || "Search"} completed.`);
      setTotalSearches((count) => count + 1);
      addActivity(`${searchType} search executed`);

      setSearchHistory((old) => [
        {
          query,
          type: searchType,
          results: searchResults.length,
          time: new Date().toLocaleTimeString(),
        },
        ...old.slice(0, 5),
      ]);
    } catch {
      setMessage("Search failed. Please build index first.");
    } finally {
      setLoading(false);
    }
  };

  const getImageUrl = (item) => {
    const fileName =
      item.title ||
      item.image_path?.split("\\").pop() ||
      item.image_path?.split("/").pop();

    return `http://127.0.0.1:8000/images/${fileName}`;
  };

  const getConfidence = (score) => {
    return `${((score || 0) * 100).toFixed(2)}%`;
  };

  const topResult = results[0];

  return (
    <div className="app">
      <div className="dashboard-shell">
        <section className="hero-section">
          <div>
            <div className="hero-badge">AI-Powered Semantic Search</div>

            <h1>Multi-Modal AI Retrieval Platform</h1>

            <p>
              A production-style search system for retrieving relevant{" "}
              <b>documents</b> and <b>images</b> using <b>CLIP</b>,{" "}
              <b>Sentence Transformers</b>, <b>FAISS</b>, and{" "}
              <b>hybrid ranking</b>.
            </p>

            <div className="hero-tags">
              <span>Text Search</span>
              <span>Image Search</span>
              <span>Hybrid Retrieval</span>
              <span>Vector Search</span>
            </div>
          </div>

          <div className="hero-status">
            <span>System Status</span>
            <strong>{metrics?.backend_status || "Checking..."}</strong>
            <p>{metrics?.retrieval_engine || "FAISS + CLIP + BM25"}</p>
          </div>
        </section>

        {message && <div className="global-message">{message}</div>}

        <section className="metric-strip">
          <div className="metric-box">
            <span>Text Documents</span>
            <strong>{metrics?.total_text_documents ?? 0}</strong>
          </div>

          <div className="metric-box">
            <span>Images Indexed</span>
            <strong>{metrics?.total_images ?? 0}</strong>
          </div>

          <div className="metric-box">
            <span>Total Searches</span>
            <strong>{totalSearches}</strong>
          </div>

          <div className="metric-box">
            <span>Last Latency</span>
            <strong>{latency ? `${latency} ms` : "--"}</strong>
          </div>
        </section>

        <SearchAnalytics />

        <main className="workspace-layout">
          <section className="glass-card upload-card">
            <div className="section-heading">
              <span>Dataset Intake</span>
              <h2>Upload & Index Data</h2>
            </div>

            <label>Document Title</label>
            <input
              value={textForm.title}
              onChange={(e) =>
                setTextForm({
                  ...textForm,
                  title: e.target.value,
                })
              }
              placeholder="Fraud Detection Report"
            />

            <label>Document Content</label>
            <textarea
              value={textForm.content}
              onChange={(e) =>
                setTextForm({
                  ...textForm,
                  content: e.target.value,
                })
              }
              placeholder="Paste document content here..."
            />

            <label>Category</label>
            <input
              value={textForm.category}
              onChange={(e) =>
                setTextForm({
                  ...textForm,
                  category: e.target.value,
                })
              }
              placeholder="finance, healthcare, ecommerce"
            />

            <button onClick={uploadText} disabled={loading}>
              Upload Text Document
            </button>

            <div className="divider" />

            <label>Upload Image</label>
            <input
              type="file"
              accept="image/*"
              onChange={(e) => setImageFile(e.target.files[0])}
            />

            <button onClick={uploadImage} disabled={loading}>
              Upload Image
            </button>

            <button className="success-btn" onClick={buildIndex} disabled={loading}>
              {indexing ? "Building Index..." : "Build FAISS Index"}
            </button>

            {indexing && (
              <div className="index-progress-box">
                <div
                  className="circle-progress"
                  style={{
                    background: `conic-gradient(#22c55e ${
                      indexProgress * 3.6
                    }deg, #27272a 0deg)`,
                  }}
                >
                  <div className="circle-inner">
                    <strong>{indexProgress}%</strong>
                  </div>
                </div>

                <div className="index-progress-text">
                  <h4>Indexing Dataset</h4>
                  <p>Creating FAISS vectors for documents and images...</p>
                </div>
              </div>
            )}

            {uploadNotice && <div className="upload-notice">{uploadNotice}</div>}

            <div className="engine-card">
              <h3>Retrieval Stack</h3>
              <p>
                <b>Text:</b> Sentence Transformers
              </p>
              <p>
                <b>Vision:</b> CLIP ViT-B/32
              </p>
              <p>
                <b>Index:</b> FAISS
              </p>
              <p>
                <b>Ranking:</b> BM25 + Cosine Similarity
              </p>
            </div>
          </section>

          <section className="glass-card search-card">
            <div className="section-heading center">
              <span>Semantic Retrieval</span>
              <h2>Search Workspace</h2>
            </div>

            <div className="search-controls">
              <input
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Try: car, dog, truck, ship, medical scan..."
              />

              <select
                value={searchType}
                onChange={(e) => setSearchType(e.target.value)}
              >
                <option value="text">Text Search</option>
                <option value="image">Image Search</option>
                <option value="hybrid">Hybrid Search</option>
              </select>

              <select value={topK} onChange={(e) => setTopK(e.target.value)}>
                <option value="5">Top 5</option>
                <option value="10">Top 10</option>
                <option value="20">Top 20</option>
              </select>

              <button onClick={runSearch} disabled={loading || indexing}>
                Search
              </button>
            </div>

            {topResult && (
              <div className="insight-panel">
                <div>
                  <span>Top Match</span>
                  <strong>
                    {topResult.display_name || topResult.title || topResult.id}
                  </strong>
                </div>

                <div>
                  <span>Confidence</span>
                  <strong>{getConfidence(topResult.semantic_score)}</strong>
                </div>

                <div>
                  <span>Latency</span>
                  <strong>{latency} ms</strong>
                </div>
              </div>
            )}

            <div className="results">
              {results.length === 0 ? (
                <div className="empty-state">
                  <h3>Ready for Retrieval</h3>
                  <p>
                    Upload text/images or use the preloaded dataset, build the
                    FAISS index, and run a search to view ranked results.
                  </p>
                </div>
              ) : (
                results.map((item, index) => (
                  <div className="result-card" key={`${item.id}-${index}`}>
                    <div className="result-rank">#{index + 1}</div>

                    <div className="result-body">
                      <div className="result-header">
                        <h3>{item.display_name || item.title || item.id}</h3>
                        <span>{item.file_type}</span>
                      </div>

                      {item.image_path && (
                        <div className="image-preview-box">
                          <img
                            src={getImageUrl(item)}
                            alt={item.display_name || item.title}
                            className="result-image"
                          />

                          <div className="image-note">
                            {item.display_name || item.title}
                          </div>
                        </div>
                      )}

                      {item.content && <p>{item.content}</p>}

                      <div className="score-row">
                        <span>
                          Confidence <b>{getConfidence(item.semantic_score)}</b>
                        </span>
                        <span>
                          Semantic <b>{item.semantic_score ?? "--"}</b>
                        </span>
                        <span>
                          BM25 <b>{item.bm25_score ?? "--"}</b>
                        </span>
                        <span>
                          Final <b>{item.final_score ?? "--"}</b>
                        </span>
                      </div>
                    </div>
                  </div>
                ))
              )}
            </div>
          </section>
        </main>

        <section className="operations-grid">
          <div className="glass-card compact-card">
            <h2>Search History</h2>

            {searchHistory.length === 0 ? (
              <p className="muted">No searches yet.</p>
            ) : (
              searchHistory.map((item, index) => (
                <div className="history-item" key={index}>
                  <strong>{item.query}</strong>
                  <span>{item.type} Search</span>
                  <small>
                    {item.results} results • {item.time}
                  </small>
                </div>
              ))
            )}
          </div>

          <SystemHealth />

          <ActivityFeed activities={activities} />
        </section>
      </div>
    </div>
  );
}

export default App;