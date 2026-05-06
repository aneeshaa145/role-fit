import axios from 'axios'

const api = axios.create({
    baseURL: 'http://localhost:8000/api/',
    headers: {
        'Accept': 'application/json',
    },
})

export async function uploadResume(file) {
    const formData = new FormData()
    formData.append('file', file)

    try {
        const response = await api.post('upload/', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        })
        const data = response.data
        if (!data.success) {
            throw new Error(data.error || 'Upload failed')
        }
        return data.data // { resume_id, file_url }
    } catch (err) {
        console.error("Upload Error:", err.response?.data)
        throw err
    }
}

export async function analyzeResume(resume_id, job_description, title) {
    if (!resume_id) throw new Error("resume_id is required")

    try {
        const response = await api.post('analyze/', {
            resume_id,
            job_description,
            title,
        })
        const data = response.data
        if (!data.success) {
            throw new Error(data.error || 'Analysis failed')
        }
        return data.data // { analysis_id, match_score, matched_skills, missing_skills, suggestions }
    } catch (err) {
        console.error("Analyze Error:", err.response?.data)
        throw err
    }
}

export default api