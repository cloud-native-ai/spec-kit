# Notification contract (legacy namespace)

- **AB-01**: Every notification carries a stable event id.
- **AB-02**: A notification is delivered at most once per subscriber.

The clause markers above use the legacy two-letter prefix `AB`, which the
canonical extractor does not recognize (`clause_extract` reads only `C-<digits>`):
the file reads as `md-none` with zero extractable clauses while legacy markers
are visibly present. The gate must name this as a namespace read gap, not as
"no clause form".