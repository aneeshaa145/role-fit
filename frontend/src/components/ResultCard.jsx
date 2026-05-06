export default function ResultCard({ title, subtitle, score, children }) {
    return (
        <div className="overflow-hidden rounded-3xl border border-slate-800 bg-slate-900/90 p-6 shadow-soft">
            <div className="flex items-center justify-between gap-4">
                <div>
                    <p className="text-sm uppercase tracking-[0.24em] text-slate-500">{subtitle}</p>
                    <h2 className="mt-2 text-2xl font-semibold text-white">{title}</h2>
                </div>
                {score !== undefined && (
                    <div className="rounded-3xl bg-slate-950 px-4 py-3 text-right shadow-sm shadow-slate-950/20">
                        <p className="text-xs uppercase tracking-[0.24em] text-slate-500">Match</p>
                        <p className="mt-1 text-3xl font-semibold text-emerald-400">{score}%</p>
                    </div>
                )}
            </div>
            <div className="mt-6 text-slate-300">{children}</div>
        </div>
    )
}
