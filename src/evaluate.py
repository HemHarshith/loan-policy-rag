from ask import ask
from search import build_index

REFUSE = "i don't know"

# question, words the answer must contain, sections search must find
CASES = [
    ("Can someone with a credit score of 690 get a loan?", ["manager", "700"],
     ["01_personal_eligibility.md - Credit score", "04_business_eligibility.md - Credit score"]),
    ("What happens if I pay my EMI late?", ["3", "2%"],
     ["09_repayment_prepayment.md - Late payment (all loans)"]),
    ("What is the minimum monthly income for a personal loan?", ["30,000"],
     ["01_personal_eligibility.md - Age and income"]),
    ("What is the largest personal loan I can get?", ["15,00,000"],
     ["03_personal_pricing.md - Amount and tenure"]),
    ("What is the personal loan interest rate for a score of 730?", ["13%"],
     ["03_personal_pricing.md - Interest (yearly)"]),
    ("How much can I borrow against commercial property?", ["65%"],
     ["07_collateral.md - Loan-to-value limits"]),
    ("Who can approve a loan of Rs 30,00,000?", ["credit manager"],
     ["10_approval_limits.md - Who can approve"]),
    ("What is the charge for prepaying a personal loan in month 10?", ["3%"],
     ["09_repayment_prepayment.md - Personal loan prepayment"]),
    ("What happens if a covenant breach is not fixed?", ["1%"],
     ["08_covenants.md - Breach"]),
    ("Do you offer car loans?", [REFUSE], []),
    ("What is the interest rate on a gold loan?", [REFUSE], []),
]

if __name__ == "__main__":
    collection = build_index()
    found = correct = searchable = 0
    for question, words, needed in CASES:
        answer, sources = ask(collection, question)
        right = all(w.lower() in answer.lower() for w in words)
        correct += right
        if needed:
            searchable += 1
            hit = all(s in sources for s in needed)
            found += hit
        if not right:
            print(f"\nFAIL: {question}\n  Answer: {answer}")
            if needed:
                print("  Search found what was needed:", hit)
    print(f"\nRetrieval: {found}/{searchable}   Answers: {correct}/{len(CASES)}")