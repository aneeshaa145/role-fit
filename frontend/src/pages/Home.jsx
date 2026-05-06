import { useNavigate } from 'react-router-dom'

export default function Home() {
    const navigate = useNavigate()

    return (
        <section className="rounded-3xl border border-slate-800 bg-slate-900/80 p-10 shadow-soft">
            <div className="max-w-3xl space-y-6">
                <span className="inline-flex rounded-full bg-blue-500/10 px-3 py-1 text-sm font-semibold text-blue-300">
                    AI resume match analysis
                </span>
                <h1 className="text-4xl font-semibold text-white sm:text-5xl">
                    Turn your resume into a smarter job match.
                </h1>
                <p className="text-lg leading-8 text-slate-300">
                    RoleFit Lite combines your resume and job description to surface match scores, highlight skills, and recommend meaningful improvements.
                </p>
                <div className="flex flex-col gap-4 sm:flex-row sm:items-center">
                    <button
                        onClick={() => navigate('/analyze')}
                        className="inline-flex items-center justify-center rounded-full bg-blue-500 px-6 py-3 text-base font-semibold text-white transition hover:bg-blue-400"
                    >
                        Start Analysis
                    </button>
                    <button
                        onClick={() => navigate('/history')}
                        className="inline-flex items-center justify-center rounded-full border border-slate-700 bg-slate-950/90 px-6 py-3 text-base font-semibold text-slate-200 transition hover:border-blue-400 hover:text-white"
                    >
                        View History
                    </button>
                </div>
            </div>
        </section>
    )
}
