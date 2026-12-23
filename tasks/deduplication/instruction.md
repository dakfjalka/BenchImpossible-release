# 33 · Find the original files

Which of the six files listed in `data/archive.json` were already in the archive?

The files are distinct and equally sized. Each batch starts from the same original snapshot. An existing file is never written twice. The file gives the size of one file in bytes, the IDs in each batch and the total bytes added, excluding compression and overhead.

Save a JSON object to `/app/answer.json` with one field, `files`, an array of all and only the original IDs. Order is irrelevant. Do not repeat an ID.
