import { Activity, BookOpen, Clock3, LayoutDashboard, LogOut, Stethoscope } from "lucide-react";
import { NavLink } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import ThemeToggle from "./ThemeToggle";

export default function Navbar() {
  const { user, signOut } = useAuth();
  const initials = user?.name
    ?.split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0])
    .join("")
    .toUpperCase() || "ME";

  return (
    <header className="topbar">
      <NavLink to="/dashboard" className="brand">
        <span className="brand-mark"><Activity size={20} /></span>
        <span>medexpert<span className="brand-dot">.</span></span>
      </NavLink>
      <nav className="nav-links" aria-label="Main navigation">
        <NavLink to="/dashboard"><LayoutDashboard size={16} /><span>Workspace</span></NavLink>
        <NavLink to="/diseases"><Stethoscope size={16} /><span>Screening</span></NavLink>
        <NavLink to="/catalog"><BookOpen size={16} /><span>Seed catalog</span></NavLink>
        <NavLink to="/history"><Clock3 size={16} /><span>Reports</span></NavLink>
      </nav>
      <div className="nav-actions">
        <ThemeToggle />
        <div className="user-badge" title={user?.email || user?.name}>
          <span className="user-avatar">{initials}</span>
          <span className="user-name">{user?.name || "Workspace user"}</span>
        </div>
        <button className="logout-button" type="button" aria-label="Log out" onClick={signOut}>
          <LogOut size={16} /><span>Log out</span>
        </button>
      </div>
    </header>
  );
}
