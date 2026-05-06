import { useRef } from 'react'

export default function UploadBox({ file, onFileChange }) {
    const fileInputRef = useRef(null)

    return (
        <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
            <label className="flex min-h-[220px] flex-col items-center justify-center gap-4 rounded-3xl border-2 border-dashed border-slate-700 bg-slate-950/70 p-6 text-center transition hover:border-blue-400">
                <span className="text-slate-300">Upload your resume (PDF)</span>
                <span className="text-sm text-slate-500">Drop file here or click to browse</span>
                <button
                    type="button"
                    className="rounded-full bg-blue-500 px-4 py-2 text-white shadow-sm shadow-blue-500/20 hover:bg-blue-400"
                    onClick={(event) => {
                        event.preventDefault()
                        fileInputRef.current?.click()
                    }}
                >
                    Choose File
                </button>
                {file && <span className="text-sm text-green-300">{file.name}</span>}
                <input
                    ref={fileInputRef}
                    type="file"
                    accept="application/pdf"
                    className="hidden"
                    onChange={(event) => onFileChange(event.target.files?.[0])}
                />
            </label>
        </div>
    )
}
