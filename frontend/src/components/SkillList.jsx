export default function SkillList({ title, skills, variant = 'default' }) {
    const baseClass = 'inline-flex items-center rounded-full px-3 py-1 text-sm font-medium ring-1 ring-inset'
    const style =
        variant === 'missing'
            ? 'bg-rose-500/10 text-rose-200 ring-rose-500/20'
            : 'bg-emerald-500/10 text-emerald-200 ring-emerald-500/20'

    if (!skills || skills.length === 0) {
        return null
    }

    return (
        <div className="space-y-3">
            <div className="text-sm font-semibold text-slate-300">{title}</div>
            <div className="flex flex-wrap gap-2">
                {skills.map((skill) => (
                    <span key={skill} className={`${baseClass} ${style}`}>
                        {skill}
                    </span>
                ))}
            </div>
        </div>
    )
}
