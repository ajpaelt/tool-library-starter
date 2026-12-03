import { ApiResponseBody, ApiQuestionBody } from "../types"


export default function ChatGrid(props: {messages: (ApiResponseBody | ApiQuestionBody)[]}) {

    const { messages } = props
    console.log(messages)
    
    return (
        <ul>
            {messages.map((message, index) => (
                <li key={index}>
                    <p>{"question" in message ? message.question : message.answer}</p>
                </li>)
                )
            }
        </ul>
    )
}