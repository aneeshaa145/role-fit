import { Routes, Route, NavLink } from 'react-router-dom'
import Home from './pages/Home'
import Analyze from './pages/Analyze'
import Result from './pages/Result'
import History from './pages/History'

const navLinkClass = ({ isActive }) =>
    isActive
        ? 'text-white border-b-2 border-blue-400 pb-2'
        : 'text-slate-400 hover:text-white'

function App() {
    return (
        <div className="min-h-screen bg-slate-950 text-slate-100">
            <header className="border-b border-slate-800 bg-slate-900/90 backdrop-blur">
                <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
                    <div>
                        <div className="text-2xl font-semibold text-white">RoleFit Lite</div>
                        <p className="text-sm text-slate-400">AI resume match analysis for job opportunities</p>
                    </div>
                    <nav className="flex gap-6 text-sm font-medium">
                        <NavLink to="/" className={navLinkClass} end>
                            Home
                        </NavLink>
                        <NavLink to="/analyze" className={navLinkClass}>
                            Analyze
                        </NavLink>
                        <NavLink to="/result" className={navLinkClass}>
                            Result
                        </NavLink>
                        <NavLink to="/history" className={navLinkClass}>
                            History
                        </NavLink>
                    </nav>
                </div>
            </header>
            <main className="mx-auto max-w-6xl px-6 py-10">
                <Routes>
                    <Route path="/" element={<Home />} />
                    <Route path="/analyze" element={<Analyze />} />
                    <Route path="/result" element={<Result />} />
                    <Route path="/history" element={<History />} />
                </Routes>
            </main>
        </div>
    )
}

export default App
