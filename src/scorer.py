def shortlist(score):

    if score >= 75:
        return "Shortlisted"

    elif score >= 50:
        return "Moderate Match"

    else:
        return "Rejected"