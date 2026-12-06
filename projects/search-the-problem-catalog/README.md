# Search the problem catalog

A search engine over this site's own problems, built stage by stage and measured at every stage: an inverted index and BM25, a dense index on the real embedding model, fusion, a Jev rerank, and queries written the way people search, scored with recall at k and MRR. 22 functions.

Built step by step on [Deep-Agnt](https://deep-agnt.com/projects/catalog-search): 19 of 22 steps passed, each graded by tests.

- [x] Step 1: Tokens
- [x] Step 2: What gets indexed
- [x] Step 3: The inverted index
- [x] Step 4: Document lengths
- [x] Step 5: How rare a word is
- [x] Step 6: One term's score
- [x] Step 7: Score every document
- [x] Step 8: Rank by BM25
- [x] Step 9: Batches
- [x] Step 10: Embed the catalog
- [x] Step 11: Rank by meaning
- [x] Step 12: Embed the queries
- [x] Step 13: Reciprocal rank fusion
- [x] Step 15: Where the answer landed
- [x] Step 16: Recall at k
- [x] Step 17: Mean reciprocal rank
- [x] Step 18: Score one stage
- [x] Step 20: Build the engine
- [x] Step 22: Say what happened
