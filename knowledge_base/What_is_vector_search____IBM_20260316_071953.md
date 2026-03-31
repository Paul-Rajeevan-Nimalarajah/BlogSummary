# What is vector search? | IBM

**Source URL:** [https://www.ibm.com/think/topics/vector-search#:~:text=Vector%20search%20is%20a%20search,models%20and%20artificial%20intelligence%20applications.](https://www.ibm.com/think/topics/vector-search#:~:text=Vector%20search%20is%20a%20search,models%20and%20artificial%20intelligence%20applications.)
**Date Added:** 2026-03-16T07:19:53.146975

## Keywords
`Vector search`, `embeddings`, `semantic search`, `k-nearest neighbor search`, `dense vectors`, `vector database`, `hierarchical navigable small world`, `cosine similarity`, `latent features`, `natural language processing`

## Detailed Summary
# Comprehensive Technical Summary: Vector Search Technology

## 1. Introduction to Vector Search
Vector search is a advanced search technique designed to find similar items or data points within large collections by representing them as **vectors** (or embeddings). 

*   **Definition of Vectors:** Numerical representations of data (words, documents, images, videos, or entities) that capture semantic relationships.
*   **Core Mechanism:** Unlike keyword matching, vector search uses **vector similarity search** techniques, such as k-nearest neighbor (kNN) search, to retrieve data based on distance metrics in a mathematical space.
*   **The Shift in Search:** It moves search from simple character matching to **semantic search**, focusing on the intent and context behind a query.

---

## 2. Traditional Keyword Search vs. Semantic Vector Search
The article distinguishes between these two methodologies using conceptual and technical comparisons.

### A. Conceptual Comparison (The Pizza Example)
*   **Traditional Search:** A query for "best pizza restaurant" looks for pages containing those exact strings. It misses relevant content that doesn't use those specific words.
*   **Semantic Vector Search:** Understands the intent. It retrieves content about "top-rated" or "highly recommended" pizza places, even if the exact keyword "best" is absent.

### B. Technical Representation
*   **Traditional:** Uses discrete tokens, tags, or metadata. It relies on exact matches.
*   **Vector Search:** Uses **dense vectors** in a continuous vector space. 
    *   **Dense Vectors:** Vectors where most or all elements are non-zero.
    *   **Latent Features:** Each dimension represents an underlying characteristic or attribute inferred through mathematical models. These features capture hidden patterns and relationships.

### C. Scalability and Efficiency
*   **Constraints:** Traditional methods struggle with high-dimensional data due to memory and computational limits.
*   **Dense vs. Sparse:** Traditional data is often "sparse" (mostly zeros). Embeddings are "dense," allowing them to store more information in a lower-dimensional space.
*   **Resource Usage:** Because they are more compact, embeddings require less memory and fewer compute resources for machine learning models.

---

## 3. The Vectorization Process
The workflow for implementing vector search follows a specific pipeline:

### Step 1: Data Cleaning and Pre-processing
*   Involves removing noise and standardizing text to prepare the raw dataset.

### Step 2: Choosing/Training an Embedding Model
*   A model is selected to generate embeddings for each data point. 
*   **Popular NLP Models:**
    *   Word2Vec
    *   GloVe
    *   FastText
    *   Transformer-based models (BERT, RoBERTa)

### Step 3: Storage and Indexing
*   Embeddings are stored in a **vector database** or a search engine plugin (e.g., Elasticsearch).
*   **Indexing for Speed:** To avoid slow retrieval, indexes are created using techniques like **Hierarchical Navigable Small World (HNSW)**.
    *   HNSW clusters similar vectors during construction to facilitate rapid "nearest neighbor" searches at query time.

### Step 4: Real-time Query Generation
*   An API or service must be established to process new user queries in real-time.
*   The query is converted into a vector using the **same model** used for the dataset, allowing for a direct similarity comparison.

---

## 4. Similarity Metrics
To determine the relevance of a result, the system calculates the "distance" between the query vector and document vectors.

### A. Euclidean Distance
*   Measures the straight-line distance between two points.
*   Calculated as the square root of the sum of squared differences between corresponding coordinates.

### B. Cosine Similarity
*   Measures the cosine of the angle between two vectors.
*   **Formula:** Dot product of vectors divided by the product of their magnitudes.
*   **Range:** -1 to 1.
    *   **1:** Vectors are identical in direction.
    *   **0:** Vectors are orthogonal (no similarity).
    *   **-1:** Vectors are diametrically opposed.
*   **Key Advantage:** It focuses on the **directional relationship** rather than the magnitude of the vectors.

---

## 5. Approximate Nearest Neighbor (ANN) Search
Comparing a query vector against every single vector in a massive corpus is computationally expensive.

*   **The Solution:** ANN algorithms find vectors that are "approximately" closest to the query.
*   **Trade-off:** It sacrifices a small amount of accuracy for a significant reduction in computational cost.
*   **HNSW Graphs:** A leading ANN algorithm that organizes data into "neighborhoods" with probable connections. It locates the optimal entry point in the graph and traverses to the nearest neighbors quickly.

---

## 6. Primary Use Cases
Vector search is utilized across various domains to improve retrieval accuracy.

### A. Information Retrieval
*   Enables finding documents/web pages based on similarity even when exact keywords are missing.

### B. Retrieval Augmented Generation (RAG)
*   **Framework:** Combines vector search with generative AI (LLMs like OpenAI’s GPT or IBM’s Granite).
*   **Process:** 
    1.  Vector search identifies contextually relevant passages from a large corpus.
    2.  The LLM uses this retrieved context to generate factually accurate and up-to-date responses.
*   **Applications:** Question answering, chatbots, and summarization.

### C. Hybrid Search
*   Combines vector search with keyword or metadata-based search to increase flexibility and effectiveness.

### D. Image and Video Search
*   Indexes visual content as embeddings to allow users to search for visually similar media.

### E. Recommendation Engines
*   Powers suggestions in e-commerce, streaming (music/movies), and social media by finding items similar to those a user previously liked.

### F. Geospatial Data
*   Retrieves points of interest or spatial trajectories based on proximity or pattern similarity to a query location.

## Full Notes (Original Content)
Vector search is a search technique used to find similar items or data points, typically represented as vectors, in large collections. Vectors, or embeddings, are numerical representations of words, entities, documents, images or videos. Vectors capture the semantic relationships between elements, enabling effective processing by machine learning models and artificial intelligence applications.
In contrast to traditional search, which typically uses keyword search, vector search relies on vector similarity search techniques like k-nearest neighbor search (knn) to retrieve data points similar to a query vector based on some distance metric. Vectors capture semantic relationships and similarities between data points, enabling semantic search instead of simple keyword search.
To illustrate the difference between traditional keyword and vector search, let’s go through an example. Say you are looking for information on the best pizza restaurant and you search for “best pizza restaurant” in a traditional keyword search engine. The keyword search looks for pages that contain the exact words “best”, “pizza” and “restaurant” and only returns results like “Best Pizza Restaurant” or “Pizza restaurant near me”. Traditional keyword search focuses on matching the keywords rather than understanding the context or intent behind the search.
By contrast, in a semantic vector search, the search engine understands the intent behind the query. Semantic, by definition, means relating to meaning in language, that is, semantic search understands the meaning and context of a query. In this case, it would look for content that talks about top-rated or highly recommended pizza places, even if the exact words "best pizza restaurant" are not used in the content. The results are more contextually relevant and might include articles or guides that discuss high quality pizza places in various locations.
Traditional search methods typically represent data using discrete tokens or features, such as keywords, tags or metadata. As shown in our example above, these methods rely on exact matches to retrieve relevant results. By contrast, vector search represents data as dense vectors (a vector in which most or all of the elements are non-zero) in a continuous vector space, the mathematical space in which data is represented as vectors. Each dimension of the dense vector corresponds to a latent feature or aspect of the data, an underlying characteristic or attribute that is not directly observed but is inferred from the data through mathematical models or algorithms. These latent features capture the hidden patterns and relationships in the data, enabling more meaningful and accurate representations of items as vectors in a high-dimensional space.
Traditional search methods may struggle with scalability for large datasets or high-dimensional data due to computational and memory constraints. By contrast, vector embeddings are easier to scale to larger datasets and more complex models. Unlike sparse representations of data where most of the values are zeros across dimensions, embeddings are dense vector representations having non-zero values in most dimensions. This allows vector embeddings to store more information in a smaller, lower-dimensional space, requiring less memory.1 As a result, machine learning algorithms and models can use embeddings more efficiently with fewer compute resources.
For this explainer, we will focus on the vector representations applicable under natural language processing (NLP), that is, vectors that represent words, entities or documents.
We will illustrate the vectorization process by vectorizing a small corpus of sentences: “the cat sat on the mat”, “the dog played in the yard” and “birds chirped in the trees”.
The first step to building vector embeddings is to clean and process the raw dataset. This may involve the removal of noise and standardization of the text. For our example, we won’t do any cleaning since the text is already cleaned and standardized.
Next, an embedding model is chosen to be trained on the dataset. The trained embedding model is used to generate embeddings for each data point in the dataset. For text data, popular open-source embedding models include Word2Vec, GloVe, FastText or pre-trained transformer-based models like BERT or RoBERTa2.
For our example, we’ll use Word2Vec to generate our embeddings.
Next, the embeddings are stored in a vector database or a vector search plugin for a search engine, like Elasticsearch, is used. In vector search, relevance of a search result is established by assessing the similarity between the query vector, which is generated by vectorizing the query, and the document vector, which is a representation of the data being queried. Indexes need to be created in the vector database to enable fast and efficient retrieval of embeddings based on similar queries. Techniques such as hierarchical navigable small world (HNSW) can be used to index the embeddings and facilitate similarity search at query time. HNSW organizes the dataset and enables rapid search for nearest neighbors by clustering similar vectors together during the index construction process.
Finally, a mechanism or procedure to generate vectors for new queries must be established. This typically involves creating an API or service that takes user search queries as input in real-time, processes it using the same vector model and generates a corresponding vector representation. This vector can then be used to search on the database to get the most relevant results.
Euclidean distance is a measure of the straight-line distance between two points. It is calculated as the square root of the sum of the squared differences between the corresponding coordinates of the two points.
This formula can be extended to higher-dimensional spaces by adding more terms to account for additional dimensions.
Cosine similarity is a measure of similarity between two vectors in a multi-dimensional space. It calculates the cosine of the angle between the two vectors, indicating how closely the vectors align with each other.
Mathematically, the cosine similarity, cos(θ), between two vectors is calculated as the dot product of the two vectors divided by the product of their magnitudes.
Cosine similarity ranges from -1 to 1, where:
Cosine similarity is particularly useful when dealing with vectors, as it focuses on the directional relationship between vectors rather than their magnitudes.
Although the distance metrics mentioned previously can be used to measure vector similarity, it becomes inefficient and slow to compare all possible vectors against the query vector at query time for similarity search. To solve for this, we can use an approximate-nearest neighbor (ANN) search.
Instead of finding an exact match, ANN algorithms efficiently search for the vectors that are approximately closest to a given query based on some distance metric like Euclidean distance or cosine similarity. By allowing for some level of approximation, these algorithms can significantly reduce the computational cost of nearest neighbor search without the need to compute embedding similarities across an entire corpus.
One of the most popular ANN algorithms is HNSW graphs. The hierarchical navigable small world graph structure indexes the dataset and facilitates fast search for nearest neighbors by grouping similar vectors together as it builds the index. HNSW organizes data into neighborhoods, linking them with probable connections. When indexing a dense vector, it identifies the suitable neighborhood and its potential connections, storing them in a graph structure. During an HNSW search with a dense vector query, it locates the optimal neighborhood entry point and returns the nearest neighbors.
Vector search has numerous use cases across domains due to its ability to efficiently retrieve similar items based on their vector representations. Some common applications of vector search include:
Vector search is used in search engines to retrieve documents, articles, web pages or other textual content based on their similarity to a query. It enables users to find relevant information even if the exact terms used in the query are not present in the documents.
Vector search is instrumental in the Retrieval Augmented Generation (RAG) framework for retrieving relevant context from a large corpus of text. RAG is a framework for generative AI that combines vector search with generative language models to generate responses.
In traditional language generation tasks, large language models (LLMs) like OpenAI’s GPT (Generative Pre-trained Transformer) or IBM’s Granite Models are used to construct responses based on the input prompt. However, these models may struggle to produce responses that are contextually relevant, factually accurate or up to date. RAG addresses this limitation by incorporating a retrieval step before response generation. During retrieval, vector search can be used to identify contextually pertinent information, such as relevant passages or documents from a large corpus of text, typically stored in a vector database. Next, an LLM is used to generate a response based on the retrieved context.
Beyond language generation, RAG and vector search have further applications in various other NLP tasks, including question answering, chatbots, summarization and content generation.
Vector search can be integrated into hybrid search approaches to enhance the effectiveness and flexibility of the search process. Hybrid search combines vector search with other search techniques, such as keyword-based search or metadata-based search. Vector search may be used to retrieve items based on their similarity to a query, while other search methods may be used to retrieve items based on exact matches or specific criteria.
Vector stores are used in image and video search engines to index and retrieve visual content based on similarity. Image and video embeddings are stored as vectors, enabling users to search for visually similar images or videos across large datasets.
Recommendation engines in streaming services as well as e-commerce, social media and visual media platforms can be powered by vector search. Vector search allows for the recommendation of products, movies, music or other items based on their similarity to items that users have interacted with or liked previously.
Vector search is used in geospatial data applications to to retrieve spatial data such as points of interest, geographic features or spatial trajectories based on their proximity or similarity to a query location or pattern. It enables efficient spatial search and analysis in geographic information systems and location-based services.
1 Bahaaldine Azarmi and Jeff Vestal, Vector Search for Practitioners with Elastic, Packt Publishing, 2023
2 Vicki Boykis, “What are embeddings,” 2023, https://vickiboykis.com/what_are_embeddings
3 Trey Grainger, Doug Turnbull and Max Irwin, AI Powered Search, Manning Publications, 2024
