# Write a root-cause report

Require caller-supplied `logPath`, checked hypotheses, current-run mechanism evidence, and analysis artifacts with their contributions. Read full log. Caller owns locating and maintaining it. Missing input → blocker. Run no probes or add facts.

At least one supplied hypothesis MUST be `confirmed`. If none is confirmed, stop and report root cause unestablished. Never promote falsified or blocked hypotheses.

Fill template with confirmed mechanism, alternatives, evidence and artifacts. Cite re-checkable evidence rows for every mechanism claim. Preserve canonical URLs, redaction and section conditions. Unsupported → omit or Unknown. Strip placeholders.

Print only the summary, even when a path is supplied. MUST NOT save the rendered summary to a file. The hypothesis log remains unchanged. Return save conflict or missing evidence separately.
