import axios from 'axios'

const api = axios.create({
    baseURL: 'http://localhost:8000/api/',
    headers: {
        'Accept': 'application/json',
    },
})

/**
 * Upload Resume PDF
 */
export async function uploadResume(file) {
    if (!file) throw new Error("File is required")

    const formData = new FormData()
    formData.append('file', file)

    try {
        const response = await api.post('upload/', formData)

        const data = response.data

        if (!data.success) {
            throw new Error(data.error || 'Upload failed')
        }

        return data.data // { resume_id }
    } catch (err) {
        console.error("Upload Error:", err.response?.data || err.message)
        throw err
    }
}

/**
 * Analyze Resume
 */
export async function analyzeResume(resume_id, job_description, title) {
    if (!resume_id) throw new Error("resume_id is required")
    if (!job_description) throw new Error("job_description is required")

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

        return data.data
    } catch (err) {
        console.error("Analyze Error:", err.response?.data || err.message)
        throw err
    }
}

export default api