
model = None

def get_model():
    global model
    if model is None:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer('all-MiniLM-L6-v2')
    return model

def evaluate_answer(student_answer, sample_answer):
    from sentence_transformers import util
    model = get_model()

    emb1 = model.encode(student_answer, convert_to_tensor=True)
    emb2 = model.encode(sample_answer, convert_to_tensor=True)

    similarity = util.cos_sim(emb1, emb2).item()

    marks = round(similarity * 10, 2)

    if similarity > 0.8:
        feedback = "Excellent answer"
    elif similarity > 0.5:
        feedback = "Good but can improve"
    else:
        feedback = "Needs improvement"

    return marks, feedback