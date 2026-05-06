import { useLocation, useNavigate } from 'react-router-dom'
import ResultCard from '../components/ResultCard'
import SkillList from '../components/SkillList'

export default function Result() {
    const location = useLocation()
    const navigate = useNavigate()
    const data = location.state

    if (!data) {
        return (
            <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-10 text-center shadow-soft">
                <h1 className="text-2xl font-semibold text-white">No result available yet</h1>
                <p className="mt-3 text-slate-400">Run an analysis first, then return to this page to view the match report.</p>
                <button
                    onClick={() => navigate('/analyze')}
                    className="mt-6 rounded-full bg-blue-500 px-6 py-3 text-white hover:bg-blue-400"
                >
                    Start Analysis
                </button>
            </div>
        )
    }

    return (
        <section className="space-y-8">
            <div className="grid gap-6 xl:grid-cols-[1.4fr_1fr]">
                <div className="space-y-6">
                    <ResultCard title={data.title} subtitle="Analysis summary" score={data.match_score}>
                        <p className="text-slate-300">Here is how your resume aligns with the job description you submitted.</p>
                    </ResultCard>
                    <div className="grid gap-6 lg:grid-cols-2">
                        <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
                            <h2 className="text-lg font-semibold text-white">Matched skills</h2>
                            <p className="mt-2 text-sm text-slate-400">Skills found on your resume that fit the role.</p>
                            <div className="mt-4 flex flex-wrap gap-3">
                                {data.matched_skills?.length ? (
                                    data.matched_skills.map((skill) => (
                                        <span key={skill} className="rounded-full bg-emerald-500/10 px-4 py-2 text-sm text-emerald-200">
                                            {skill}
                                        </span>
                                    ))
                                ) : (
                                    <span className="text-slate-500">No matched skills detected.</span>
                                )}
                            </div>
                        </div>
                        <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
                            <h2 className="text-lg font-semibold text-white">Missing skills</h2>
                            <p className="mt-2 text-sm text-slate-400">Skills that could improve your match score.</p>
                            <div className="mt-4 flex flex-wrap gap-3">
                                {data.missing_skills?.length ? (
                                    data.missing_skills.map((skill) => (
                                        <span key={skill} className="rounded-full bg-rose-500/10 px-4 py-2 text-sm text-rose-200">
                                            {skill}
                                        </span>
                                    ))
                                ) : (
                                    <span className="text-slate-500">No missing skills. Nice work!</span>
                                )}
                            </div>
                        </div>
                    </div>
                </div>
                <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
                    <div className="flex items-center justify-between gap-4">
                        <div>
                            <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Recommendations</p>
                            <h2 className="mt-2 text-2xl font-semibold text-white">Suggestions</h2>
                        </div>
                        <span className="rounded-full bg-slate-950 px-3 py-1 text-sm text-slate-400">{data.analysis_id}</span>
                    </div>
                    <div className="mt-6 space-y-4">
                        {data.suggestions?.length ? (
                            data.suggestions.map((suggestion, index) => (
                                <div key={index} className="rounded-3xl bg-slate-950/80 p-4 text-slate-300 shadow-sm shadow-slate-950/20">
                                    <p>{suggestion}</p>
                                </div>
                            ))
                        ) : (
                            <p className="text-slate-500">No suggestions were returned for this analysis.</p>
                        )}
                    </div>
                </div>
            </div>
        </section>
    )
}
