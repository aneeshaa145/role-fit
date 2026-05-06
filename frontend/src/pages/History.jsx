import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'

const HISTORY_KEY = 'rolefit-lite-history'

export default function History() {
    const [history, setHistory] = useState([])
    const navigate = useNavigate()

    useEffect(() => {
        const raw = localStorage.getItem(HISTORY_KEY)
        setHistory(raw ? JSON.parse(raw) : [])
    }, [])

    return (
        <section className="space-y-6">
            <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-soft">
                <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
                    <div>
                        <p className="text-sm uppercase tracking-[0.24em] text-slate-500">History</p>
                        <h1 className="mt-2 text-3xl font-semibold text-white">Recent analyses</h1>
                    </div>
                    <button
                        onClick={() => navigate('/analyze')}
                        className="inline-flex items-center justify-center rounded-full bg-blue-500 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-400"
                    >
                        New Analysis
                    </button>
                </div>
            </div>
            {history.length === 0 ? (
                <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-10 text-center shadow-soft">
                    <p className="text-slate-400">No analyses yet. Run your first resume analysis to see a history card.</p>
                </div>
            ) : (
                <div className="grid gap-6 lg:grid-cols-2">
                    {history.map((item) => (
                        <div key={item.analysis_id} className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
                            <div className="flex items-center justify-between gap-4">
                                <div>
                                    <h2 className="text-xl font-semibold text-white">{item.title}</h2>
                                    <p className="text-sm text-slate-400">{new Date(item.created_at).toLocaleString()}</p>
                                </div>
                                <span className="rounded-full bg-slate-950 px-3 py-2 text-sm text-slate-300">{item.match_score}%</span>
                            </div>
                            <div className="mt-4 text-slate-300">
                                Analysis ID: <span className="text-slate-400">{item.analysis_id}</span>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </section>
    )
}
