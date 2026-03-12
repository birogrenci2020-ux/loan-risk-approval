def loan_decision(income, credit_score, debt_ratio):
    
    score = 0
    
    if income > 50000:
        score += 1
    if credit_score > 700:
        score += 1
    if debt_ratio < 0.4:
        score += 1
    
    if score >= 2:
        return "Loan Approved"
    else:
        return "Loan Rejected"


print(loan_decision(60000, 720, 0.3))
