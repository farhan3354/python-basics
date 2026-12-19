
student_ids = ["ST_101", "ST_102", "ST_103", "ST_104", "ST_105"]
final_scores = [92, 45, 78, 58, 81]

def categorize_student_records(ids, scores):
    return {
        student_id: {
            "score": score,
            "tier": (
                "Distinction" if score >= 85
                else "Satisfactory" if score >= 60
                else "Remedial"
            )
        }
        for student_id, score in zip(ids, scores)
    }

result = categorize_student_records(student_ids, final_scores)
print(result)
print(result["ST_102"]["tier"])
print(result["ST_101"]["tier"])
