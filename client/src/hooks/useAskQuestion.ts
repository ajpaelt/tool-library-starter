import { useState, useEffect } from "react";
import { postQuestion } from "../api/ask";
import { ApiQuestionBody, ApiResponseBody } from "../types";
import { ApiError } from "../api/client";



export function useAskQuestion() {
    const [isLoading, setIsLoading] = useState<boolean>(false)
    const [answer, setAnswer] = useState<ApiResponseBody>()
    const [error, setError] = useState<string | null>()
    const [messages, setMessages] = useState<(ApiResponseBody | ApiQuestionBody)[]>([])

    async function askQuestion(body: ApiQuestionBody) {
        try {
            const response = await postQuestion(body)
            setAnswer(response)
            setMessages((prev) => [...prev, body, response])
        }
        catch (err) {
            setError(err instanceof ApiError ? err.message : "Something went wrong")
        }
        finally {
            setIsLoading(false)
        }
    }

    return {isLoading, askQuestion, error, answer, messages}
}