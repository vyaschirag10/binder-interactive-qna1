import pandas as pd
from fuzzywuzzy import process

# Step 1: Load the Excel master file
file_path = 'master.xlsx'  # Make sure your Excel file is in the same folder
try:
    df = pd.read_excel(file_path)
    print("Master file loaded successfully!")
except FileNotFoundError:
    print(f"File '{file_path}' not found. Upload it to the same folder as this notebook.")
    df = pd.DataFrame()

# Check columns
if 'Question' not in df.columns or 'Answer' not in df.columns:
    print("Master file must have 'Question' and 'Answer' columns.")
    df = pd.DataFrame(columns=['Question', 'Answer'])

# Step 2: Fuzzy search function
def get_answer_fuzzy(user_question, df, threshold=70):
    if df.empty:
        return "Master file is empty or not loaded correctly."
    questions = df['Question'].astype(str).tolist()
    matches = process.extract(user_question, questions, limit=5)
    best_matches = [match for match in matches if match[1] >= threshold]
    if not best_matches:
        return "No matching answer found in master file."
    answers = []
    for match in best_matches:
        matched_question = match[0]
        answer_row = df[df['Question'] == matched_question]['Answer'].tolist()
        answers.extend(answer_row)
    return answers

# Step 3: Interactive session
print("\nInteractive Q&A (type 'exit' to quit):")
while True:
    user_input = input("Enter your question: ")
    if user_input.lower() == 'exit':
        print("Exiting interactive session.")
        break
    response = get_answer_fuzzy(user_input, df)
    print("Answer:", response)