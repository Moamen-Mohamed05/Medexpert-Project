import { Outlet } from "react-router-dom";
import DisclaimerBanner from "../components/common/DisclaimerBanner";
import Navbar from "../components/common/Navbar";

export default function MainLayout() {
  return (
    <div className="site-frame">
      <Navbar />
      <main className="app-shell">
        <DisclaimerBanner />
        <Outlet />
      </main>
      <footer className="footer">
        MedExpert <span>·</span> Local demo workspace <span>·</span> Preliminary screening only
      </footer>
    </div>
  );
}
