# Data Classification Guide — step by step

Sample / Demo only. Adapt every level and rule to your own
organisation before use.

## 1. List what you hold
Write down each type of data, not each file: "customer contact
list", "salary bands", "website content". One row per type in
`data-classification-guide.csv`.

## 2. Ask the harm question
For each type ask: "If this appeared in public tomorrow, how bad
would it be?" No harm = Public. Embarrassing = Internal. Real
damage to people or the business = Confidential. Severe damage,
fraud, or identity theft = Restricted.

## 3. Name an owner
One role owns each data type and decides who may access it.
"Everyone" is not an owner. The summary script flags rows with
no owner.

## 4. Write the handling rules
For each type record where it is stored and how it may be shared.
Restricted data: encrypted storage, named access, access logging,
never ordinary email or chat attachments.

## 5. Label and train
Put the level in the document header or file name where practical,
and show staff the four levels with examples from their own work.
People follow rules they understand with examples they recognise.

## 6. Review
Re-check each row on its review date, and whenever a new system,
supplier, or data type appears. Data that was Internal can become
Confidential when it is combined with other data.
