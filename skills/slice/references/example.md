# Find overdue loans

In this example, a library wants an overdue filter in the API and loan list, plus an overdue flag in the nightly CSV. Keep the default list unchanged. Leave reminders alone.

Use the existing rule. Loan A was due yesterday, B is due today and C was due yesterday but has been returned. Only A is overdue.

Target `main`. The API and CSV can land in either order. Stack the list on the API. Only the list waits for the owner to choose the filter label.

## API · `overdue-api` into `main`

Change `api/loans.py` and `tests/test_loans.py`. Run `pytest tests/test_loans.py` to check that filtering precedes pagination. Start the server with rows ordered B, C, A. Request `/loans?overdue=true&limit=1` and expect A. Omit the filter and expect B. Without a limit, the filtered list must contain A alone.

On the same machine, run `make bench-loans` with 10,000 loans. Measure unfiltered p95 latency on `main` before editing. Repeat on the candidate with and without filtering. The example project's limit for either query is 100 ms at p95.

## CSV · `overdue-csv` into `main`

Change `reports/loans.py` and `tests/test_reports.py`. Run `pytest tests/test_reports.py` to check the new `overdue` column against all three loans. Run the nightly job locally and open the CSV. Expect yes for A and no for B and C.

## List · `overdue-list` into `overdue-api`

Change `web/Loans.tsx` and `web/Loans.test.tsx`. Run `npm test -- Loans` to check that clearing the filter removes the query parameter. In the browser, toggle it twice by keyboard. Expect A alone, then all three. Record both steps. Before merge, have a human review the label and confirm focus stays on the toggle.

## Delivery

After the API lands, check the list PR’s base. If it already merged into the old API branch, check for a missing list change on `main`. On `main`, repeat the API and keyboard checks and confirm the nightly export still contains all three rows with the correct flags.
