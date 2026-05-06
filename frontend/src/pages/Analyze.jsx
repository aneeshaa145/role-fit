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

    const handleSubmit = async () => {
        if (!file || !title.trim() || !jobDescription.trim()) {
            setError('Please upload resume, title, and job description.')
            return
        }

        setError('')
        setLoading(true)

        try {
            // STEP 1: Upload resume
            const uploadData = await uploadResume(file)
            console.log("Upload Response:", uploadData)

            // Normalize resume_id (VERY IMPORTANT)
            const resumeId =
                uploadData.resume_id ||
                uploadData.id ||
                uploadData.resume

            if (!resumeId) {
                throw new Error("Backend did not return resume_id")
            }

            // STEP 2: Analyze resume
            const analysisData = await analyzeResume(
                resumeId,
                jobDescription,
                title
            )

            console.log("Analysis Response:", analysisData)

            // STEP 3: Save history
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

            // STEP 4: Navigate to result page
            navigate('/result', { state: resultPayload })

        } catch (err) {
            console.error(err)
            setError(err.message || 'Something went wrong during analysis.')
        } finally {
            setLoading(false)
        }
    }

    const canSubmit = file && title.trim() && jobDescription.trim()

    return (
        <section className="space-y-8">
            <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-soft">
                <div className="mb-6 max-w-3xl">
                    <p className="text-sm uppercase tracking-[0.24em] text-slate-500">
                        Analyze Resume
                    </p>
                    <h1 className="mt-3 text-3xl font-semibold text-white">
                        Upload your resume and get AI match report
                    </h1>
                </div>

                <div className="grid gap-6 lg:grid-cols-[1.2fr_1fr]">
                    <UploadBox file={file} onFileChange={setFile} />

                    <div className="space-y-6 rounded-3xl border border-slate-800 bg-slate-950/80 p-6">

                        {/* TITLE */}
                        <div>
                            <label className="text-sm text-slate-300">Job Title</label>
                            <input
                                value={title}
                                onChange={(e) => setTitle(e.target.value)}
                                className="w-full mt-2 rounded-xl bg-slate-900 p-3 text-white"
                                placeholder="Software Engineer"
                            />
                        </div>

                        {/* DESCRIPTION */}
                        <div>
                            <label className="text-sm text-slate-300">Job Description</label>
                            <textarea
                                value={jobDescription}
                                onChange={(e) => setJobDescription(e.target.value)}
                                rows={8}
                                className="w-full mt-2 rounded-xl bg-slate-900 p-3 text-white"
                                placeholder="Paste job description..."
                            />
                        </div>

                        {/* ERROR */}
                        {error && (
                            <div className="text-red-400 text-sm">
                                {error}
                            </div>
                        )}

                        {/* BUTTON */}
                        <button
                            onClick={handleSubmit}
                            disabled={!canSubmit || loading}
                            className="w-full rounded-full bg-blue-500 py-3 text-white font-semibold disabled:opacity-50"
                        >
                            {loading ? 'Analyzing...' : 'Analyze Resume'}
                        </button>

                    </div>
                </div>
            </div>
        </section>
    )
}