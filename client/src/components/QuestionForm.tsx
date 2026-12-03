import {type SubmitEvent, useState } from "react";
import { ApiQuestionBody } from "../types";


interface QuestionFormProps {
    askQuestion: (body: ApiQuestionBody) => Promise<void>
}

export default function QuestionForm(props: QuestionFormProps) {
    const { askQuestion } = props

    const [question, setQuestion] = useState<string>("")
    

    async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
        e.preventDefault()
        const body = {"question": question}
        await askQuestion(body)
        setQuestion("")
    }

    return (
        <>
            <form className="question-form-box" onSubmit={handleSubmit}>
                <label className="question-box__label" htmlFor="question">
                    Ask:
                </label>
                <textarea name="question"
                className="question-form-box-input"
                value={question}
                onChange={(e) => setQuestion(e.target.value)} />
                <button type="submit" name="btn" value="enter">Enter</button>
            </form>
        </>
    )
}