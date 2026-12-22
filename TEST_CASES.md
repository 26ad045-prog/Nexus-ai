# Basic Test Cases

| ID | Test | Input / action | Expected result |
|---|---|---|---|
| TC01 | Low indicator values | Set all indicators to 10 | Scores are low and category is Low |
| TC02 | High water stress | Set water to 90 | Water and connected sector scores increase |
| TC03 | High temperature | Set temperature to 90 | Agriculture, Energy, and Environment scores increase |
| TC04 | High transport stress | Set transport to 90 | Transportation and related scores increase |
| TC05 | Input lower boundary | Set an indicator to 0 | App accepts the value |
| TC06 | Input upper boundary | Set an indicator to 100 | App accepts the value |
| TC07 | Priority sector | Enter different indicator values | Highest-scoring sector is displayed |
| TC08 | Recommendations | Run an assessment | Three highest-scoring sector suggestions and coordination note appear |

## Manual test procedure
1. Install dependencies using `pip install -r requirements.txt`.
2. Run `streamlit run app.py`.
3. Change one indicator at a time.
4. Confirm that the relevant sector scores update.
5. Record screenshots and actual observations for the final report.

These are planned checks; mark them as passed only after performing them.
