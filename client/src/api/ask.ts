import { ApiQuestionBody, ApiResponseBody } from "../types"
import { apiPost } from "./client"


export const postQuestion = async(body: ApiQuestionBody): Promise<ApiResponseBody> => {
    const data = await apiPost<ApiResponseBody>("api/ask", body)
    return data
}