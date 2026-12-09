import { Activity, ArrowRight, Eye, EyeOff, Fingerprint, ShieldCheck, Sparkles } from "lucide-react";
import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import ThemeToggle from "../components/common/ThemeToggle";
import { useAuth } from "../context/AuthContext";

function destinationFrom(location) {
  const requestedPath = location.state?.from?.pathname;
  return requestedPath && requestedPath !== "/login" && requestedPath !== "/"
    ? requestedPath
    : "/dashboard";
}

export default function LoginPage() {
  const { signIn, quickDemoAccess } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [identifier, setIdentifier] = useState("");
  const [password, setPassword] = useState("");
  const [rememberMe, setRememberMe] = useState(true);
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState("");

  function completeSignIn(result) {
    if (result.error) {
      setError(result.error);
      return;
    }
    navigate(destinationFrom(location), { replace: true });
  }

  function submit(event) {
    event.preventDefault();
    setError("");
    completeSignIn(signIn(identifier, password, rememberMe));
  }

  function enterDemo() {
    setError("");
    completeSignIn(quickDemoAccess());
  }

  return (
    <main className="login-page">
      <div className="login-topbar">
        <Link className="brand" to="/login" aria-label="MedExpert home">
          <span className="brand-mark"><Activity size={20} /></span>
          <span>medexpert<span className="brand-dot">.</span></span>
        </Link>
        <ThemeToggle />
      </div>

      <div className="login-layout">
        <section className="login-aside" aria-label="About MedExpert">
          <div className="login-aside-content">
            <span className="login-kicker"><span className="live-dot" /> PRIVATE LAB WORKSPACE</span>
            <h1>Clarity begins<br />with <span>careful review.</span></h1>
            <p>Bring report extraction, human verification, and preliminary reference screening together in one calm workspace.</p>
            <div className="login-assurance">
              <span><ShieldCheck size={17} /> Human-verified results</span>
              <span><Fingerprint size={17} /> Local demo session</span>
            </div>
          </div>
          <div className="login-aside-note">
            <Sparkles size={16} />
            <span>Built for thoughtful review, not diagnosis.</span>
          </div>
          <div className="login-orbit orbit-one" />
          <div className="login-orbit orbit-two" />
        </section>

        <section className="login-card">
          <div className="login-card-heading">
            <span className="login-card-icon"><ShieldCheck size={20} /></span>
            <div>
              <div className="eyebrow">WELCOME BACK</div>
              <h2>Sign in to MedExpert</h2>
              <p>Use a username or email to enter your workspace.</p>
            </div>
          </div>

          {error && <div className="inline-error" role="alert">{error}</div>}

          <form className="login-form" onSubmit={submit}>
            <label htmlFor="login-identifier">Email or username</label>
            <input
              id="login-identifier"
              name="username"
              type="text"
              autoComplete="username"
              placeholder="you@example.com"
              value={identifier}
              onChange={(event) => setIdentifier(event.target.value)}
              required
            />

            <label htmlFor="login-password">Password</label>
            <div className="password-field">
              <input
                id="login-password"
                name="password"
                type={showPassword ? "text" : "password"}
                autoComplete="current-password"
                placeholder="At least 8 characters"
                minLength={8}
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                required
              />
              <button
                className="password-toggle"
                type="button"
                onClick={() => setShowPassword((visible) => !visible)}
                aria-label={showPassword ? "Hide password" : "Show password"}
              >
                {showPassword ? <EyeOff size={17} /> : <Eye size={17} />}
              </button>
            </div>

            <div className="login-options">
              <label className="remember-option">
                <input
                  type="checkbox"
                  checked={rememberMe}
                  onChange={(event) => setRememberMe(event.target.checked)}
                />
                <span>Remember me</span>
              </label>
              <span className="session-local"><span className="live-dot" /> Local session</span>
            </div>

            <button className="button primary login-submit" type="submit">
              Sign in <ArrowRight size={17} />
            </button>
          </form>

          <div className="login-divider"><span>OR</span></div>
          <button className="button demo-button" type="button" onClick={enterDemo}>
            <Sparkles size={16} /> Quick Demo Access
          </button>
          <p className="login-disclaimer">
            This demo sign-in is stored only in this browser. It is not server authentication;
            do not use sensitive credentials.
          </p>
        </section>
      </div>
      <footer className="login-footer">MedExpert · Preliminary laboratory-reference workflow · Not a diagnosis</footer>
    </main>
  );
}
