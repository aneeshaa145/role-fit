import axios from 'axios'

const api = axios.create({
    baseURL: 'http://localhost:8000/api/',
    headers: {
        'Accept': 'application/json',
    },
})

export async function uploadResume(file) {
    const formData = new FormData()
    formData.append('resume', file)

    const response = await api.post('upload/', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    })
    return response.data
}

export async function analyzeResume(resume_id, job_description, title) {
    const response = await api.post('analyze/', {
        resume_id,
        job_description,
        title,
    })
    return response.data
}
