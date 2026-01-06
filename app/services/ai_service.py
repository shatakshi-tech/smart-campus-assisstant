def answer_question(question: str) -> str:
    question = question.lower()

    if "library" in question:
        return "The library is open from 9 AM to 8 PM."
    if "exam" in question:
        return "Exams are conducted mid-semester and end-semester."

    return "Sorry, I don't have information on that yet."