import { useEffect, useState } from "react";
import { getOptions, runGoal, saveConfig } from "./api.js";

const ENGINE_LABELS = {
  default: "Default (deterministic, no API key)",
  claude: "Claude (Anthropic)",
  codex: "Codex (OpenAI)",
};

export default function App() {
  const [options, setOptions] = useState({ runtimes: ["reference"], engines: ["default"], config: {} });
  const [runtime, setRuntime] = useState("reference");
  const [engine, setEngine] = useState("default");
  const [anthropicKey, setAnthropicKey] = useState("");
  const [openaiKey, setOpenaiKey] = useState("");
  const [configStatus, setConfigStatus] = useState("");

  const [objective, setObjective] = useState("");
  const [constraints, setConstraints] = useState([""]);
  const [expectedOutcome, setExpectedOutcome] = useState("");

  const [completion, setCompletion] = useState(null);
  const [error, setError] = useState("");
  const [running, setRunning] = useState(false);

  useEffect(() => {
    getOptions()
      .then((data) => {
        setOptions(data);
        if (data.config?.default_runtime) setRuntime(data.config.default_runtime);
        if (data.config?.default_engine) setEngine(data.config.default_engine);
      })
      .catch((err) => setError(err.message));
  }, []);

  const cfg = options.config || {};

  async function handleSaveConfig() {
    setConfigStatus("Saving...");
    try {
      const patch = { default_runtime: runtime, default_engine: engine };
      if (anthropicKey) patch.anthropic_api_key = anthropicKey;
      if (openaiKey) patch.openai_api_key = openaiKey;
      const masked = await saveConfig(patch);
      setOptions((prev) => ({ ...prev, config: masked }));
      setAnthropicKey("");
      setOpenaiKey("");
      setConfigStatus("Saved.");
    } catch (err) {
      setConfigStatus(`Error: ${err.message}`);
    }
  }

  async function handleRun() {
    setRunning(true);
    setError("");
    setCompletion(null);
    try {
      const payload = {
        runtime,
        engine,
        objective,
        constraints: constraints.map((c) => c.trim()).filter(Boolean),
        expected_outcome: expectedOutcome,
      };
      const data = await runGoal(payload);
      setCompletion(data.completion);
    } catch (err) {
      setError(err.message);
    } finally {
      setRunning(false);
    }
  }

  function updateConstraint(index, value) {
    setConstraints((prev) => prev.map((c, i) => (i === index ? value : c)));
  }

  return (
    <div className="app">
      <header>
        <h1>Harry AI OS</h1>
        <p className="subtitle">A model-agnostic cognitive operating layer — run a goal through a runtime and engine.</p>
      </header>

      <section className="panel">
        <h2>Configuration</h2>
        <div className="grid">
          <label>
            Runtime
            <select value={runtime} onChange={(e) => setRuntime(e.target.value)}>
              {options.runtimes.map((r) => (
                <option key={r} value={r}>{r}</option>
              ))}
            </select>
          </label>
          <label>
            Engine
            <select value={engine} onChange={(e) => setEngine(e.target.value)}>
              {options.engines.map((eng) => (
                <option key={eng} value={eng}>{ENGINE_LABELS[eng] || eng}</option>
              ))}
            </select>
          </label>
        </div>
        <div className="grid">
          <label>
            Anthropic API key <span className={cfg.anthropic_key_set ? "tag ok" : "tag off"}>{cfg.anthropic_key_set ? "configured" : "not set"}</span>
            <input type="password" value={anthropicKey} placeholder="sk-ant-..." onChange={(e) => setAnthropicKey(e.target.value)} />
          </label>
          <label>
            OpenAI API key <span className={cfg.openai_key_set ? "tag ok" : "tag off"}>{cfg.openai_key_set ? "configured" : "not set"}</span>
            <input type="password" value={openaiKey} placeholder="sk-..." onChange={(e) => setOpenaiKey(e.target.value)} />
          </label>
        </div>
        <div className="row">
          <button onClick={handleSaveConfig}>Save configuration</button>
          <span className="status">{configStatus}</span>
        </div>
      </section>

      <section className="panel">
        <h2>Goal</h2>
        <label>
          Objective
          <textarea rows={3} value={objective} placeholder="Describe what should be done" onChange={(e) => setObjective(e.target.value)} />
        </label>
        <label>Constraints</label>
        {constraints.map((c, i) => (
          <div className="row" key={i}>
            <input value={c} placeholder="A constraint" onChange={(e) => updateConstraint(i, e.target.value)} />
            <button className="ghost" onClick={() => setConstraints((prev) => prev.filter((_, idx) => idx !== i))} disabled={constraints.length === 1}>
              Remove
            </button>
          </div>
        ))}
        <button className="ghost" onClick={() => setConstraints((prev) => [...prev, ""])}>+ Add constraint</button>
        <label>
          Expected outcome
          <input value={expectedOutcome} placeholder="Optional" onChange={(e) => setExpectedOutcome(e.target.value)} />
        </label>
        <div className="row">
          <button className="primary" onClick={handleRun} disabled={running || !objective.trim()}>
            {running ? "Running..." : "Run goal"}
          </button>
        </div>
      </section>

      {error && <div className="error">{error}</div>}

      {completion && <Result completion={completion} />}
    </div>
  );
}

function Result({ completion }) {
  const status = completion.status;
  return (
    <section className="panel result">
      <h2>
        Result <span className={`badge ${status === "completed" ? "ok" : "warn"}`}>{status}</span>
      </h2>

      <h3>Lifecycle trace</h3>
      <ol className="trace">
        {(completion.trace?.events || []).map((event, i) => (
          <li key={i}>
            <span className="stage">{event.stage}</span>
            <span className="msg">{event.message}</span>
          </li>
        ))}
      </ol>

      <h3>Plan</h3>
      <ListBlock label="Steps" items={completion.plan?.steps} ordered />
      <ListBlock label="Review checkpoints" items={completion.plan?.review_checkpoints} />
      <ListBlock label="Uncertainty" items={completion.plan?.uncertainty} />
      <ListBlock label="Stop conditions" items={completion.plan?.stop_conditions} />

      <h3>Artifacts</h3>
      {(completion.artifacts || []).map((artifact, i) => (
        <div className="artifact" key={i}>
          <div className="artifact-title">{artifact.title}</div>
          <pre>{artifact.content}</pre>
        </div>
      ))}

      <h3>
        Review <span className={`badge ${completion.review?.status === "accepted" ? "ok" : "warn"}`}>{completion.review?.status}</span>
      </h3>
      <ListBlock label="Findings" items={completion.review?.findings} empty="No findings." />

      <h3>Memory updates</h3>
      <ListBlock label="Records" items={(completion.memory_updates || []).map((m) => m.content)} empty="No memory updates." />

      <details>
        <summary>Raw JSON</summary>
        <pre className="raw">{JSON.stringify(completion, null, 2)}</pre>
      </details>
    </section>
  );
}

function ListBlock({ label, items, ordered, empty }) {
  const list = items || [];
  if (list.length === 0) {
    return (
      <div className="list-block">
        <span className="list-label">{label}:</span> <span className="muted">{empty || "(none)"}</span>
      </div>
    );
  }
  const List = ordered ? "ol" : "ul";
  return (
    <div className="list-block">
      <span className="list-label">{label}:</span>
      <List>
        {list.map((item, i) => (
          <li key={i}>{item}</li>
        ))}
      </List>
    </div>
  );
}
