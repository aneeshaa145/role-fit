import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import UploadBox from '../components/UploadBox'
import { uploadResume, analyzeResume } from '../api'

const HISTORY_KEY = 'rolefit-lite-history'

function appendHistory(record) {
    const raw = localStorage.getItem(HISTORY_KEY)
    const existing = raw ? JSON.parse(raw) : []
    localStorage.setItem(HISTORY_KEY, JSON.stringify([record, ...existing].slice(0, 10)))
}

export default function Analyze() {
    const [file, setFile] = useState(null)
    const [title, setTitle] = useState('')
    const [jobDescription, setJobDescription] = useState('')
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')
    const navigate = useNavigate()

    const canSubmit = file && title.trim() && jobDescription.trim()

    const handleSubmit = async () => {
        if (!canSubmit) {
            setError('Please provide a PDF resume, job title, and job description.')
            return
        }

        setError('')
        setLoading(true)

        try {
            const uploadData = await uploadResume(file)
            const analysisData = await analyzeResume(uploadData.resume_id, jobDescription, title)
            const resultPayload = {
                ...analysisData,
                title,
                job_description: jobDescription,
                created_at: new Date().toISOString(),
            }
            appendHistory({
                analysis_id: analysisData.analysis_id,
                title,
                match_score: analysisData.match_score,
                created_at: resultPayload.created_at,
            })
            navigate('/result', { state: resultPayload })
        } catch (err) {
            console.error(err)
            setError('Something went wrong while analyzing your resume. Please try again.')
        } finally {
            setLoading(false)
        }
    }

    return (
        <section className="space-y-8">
            <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-soft">
                <div className="mb-6 max-w-3xl">
                    <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Analyze Resume</p>
                    <h1 className="mt-3 text-3xl font-semibold text-white">Upload your resume and get an AI match report.</h1>
                    <p className="mt-3 text-slate-300">Provide the job title and description so RoleFit Lite can compare your resume with the opportunity.</p>
                </div>
                <div className="grid gap-6 lg:grid-cols-[1.2fr_1fr]">
                    <UploadBox file={file} onFileChange={setFile} />
                    <div className="space-y-6 rounded-3xl border border-slate-800 bg-slate-950/80 p-6 shadow-soft">
                        <div className="space-y-3">
                            <label className="block text-sm font-semibold text-slate-300">Job title</label>
                            <input
                                type="text"
                                value={title}
                                onChange={(event) => setTitle(event.target.value)}
                                placeholder="Senior Product Manager"
                                className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-blue-400 focus:outline-none focus:ring-2 focus:ring-blue-400/20"
                            />
                        </div>
                        <div className="space-y-3">
                            <label className="block text-sm font-semibold text-slate-300">Job description</label>
                            <textarea
                                value={jobDescription}
                                onChange={(event) => setJobDescription(event.target.value)}
                                rows={8}
                                placeholder="Paste the job description here..."
                                className="w-full rounded-3xl border border-slate-700 bg-slate-900 px-4 py-4 text-slate-100 placeholder:text-slate-500 focus:border-blue-400 focus:outline-none focus:ring-2 focus:ring-blue-400/20"
                            />
                        </div>
                        {error && <div className="rounded-2xl bg-rose-500/10 px-4 py-3 text-sm text-rose-200">{error}</div>}
                        <button
                            onClick={handleSubmit}
                            disabled={loading}
                            className="inline-flex items-center justify-center rounded-full bg-blue-500 px-6 py-3 text-base font-semibold text-white transition hover:bg-blue-400 disabled:cursor-not-allowed disabled:opacity-60"
                        >
                            {loading ? 'Analyzing...' : 'Analyze Resume'}
                        </button>
                    </div>
                </div>
            </div>
        </section>
    )
}
