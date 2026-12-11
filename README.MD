# RAG Agent

## Data Lakehouse

input data: ./spark_etl/data/nyc.csv

Tables:
* t_nyc_bronze
* t_nyc_silver
* t_nyc_gold

Infra/orchestration:

* docker based spark cluster and minio service
* Source code is mounted to the container and spark submit is executed within the container via docker exec.
* The delta path of the tab is queryable using duckdb.

Results

* DuckDb output

  * ![duckdb_query_output](./docs/images/duckdb_sql_gold.png)

* Great Expectations
  
  * ![great_expectations_failure_test_result](./docs/images/great_expectations_failure.png) - Made to fail to present the work.



## RAG Agent <Yet to implement>

* Introduce a Rag ingestion pipeline/script to chunk, embed and write the vectors into the vector databas(FAISS/chromadb).
* (Harness) Rag agent with
  * local ollama model
  * local embedding model to support the tokens/chunk
  * Agent Tool for the rag retrieval.
    * embed the input query + additional context (last few conversations, facts about users etc from memory(mem0) or separate tool for db/files etc., )
    * rank and retrieve from vector db
    * Attach it to the context
  * Make an llm call
  * response to client
* FASTAPI based backend api to query the llm.
* Streamlit UI for the user query input and response rendering.