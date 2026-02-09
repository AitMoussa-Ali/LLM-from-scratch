# **LLM from Scratch (Mini GPT)**

- In this project, I implemented an LLM from scratch trained on a Shakespeare dataset.  
- The goal of this project is **not** to implement a ChatGPT. It's a basic project to understand the different steps of how an LLM works.

---

## **Course Summary: LLM Concepts (from YouTube)**

### **1. Transformers**

#### **Embedding**
- For GPT-3, we have an embedding matrix of 50k words; each column represents a word, and this matrix is updated during training.  
- The embedding matrix for GPT-3 has a 12,288-dimensional space, so each vector of a word has 12,288 values.  
- Vectors that are close to each other represent words with similar meanings, e.g., *(Building, Roof, Built, Dome, Facade, Tower …)*.  
- Words are learned using data.  
- The vocabulary size of GPT-3 is 50,257 tokens.  
- After embedding each token, we add **positional embeddings** to help identify the position of the token and capture relationships between tokens.  
- The final embedding matrix contains both the trained vectors and positional information.  
- To predict the next word, we use the **Softmax function** with the unembedding matrix.

---

### **2. Attention Mechanism: "Attention is All You Need"**

- After embedding, the key question is:  
  - How does a transformer capture the context of input to predict the next word?  
  - How does an LLM distinguish the exact meaning of the same word in different contexts?

#### **Single Head Attention (QKV)**
1. **Query Matrix (Q)**  
   - Acts like asking questions.  
   - Lower dimension than the embedding matrix and updated during training.  

2. **Key Matrix (K)**  
   - Acts like answers to queries.  
   - Geometrically, queries and keys that are close to each other match well.  
   - We compute the dot product between each query-key pair to measure similarity.  
   - Higher dot product → higher match.  
   - Softmax converts these scores into probabilities.  
   - Masking sets very low or negative scores to zero probability.  
   - Result: **Attention pattern matrix**.  

3. **Value Matrix (V)**  
   - Determines "what information to take forward".  
   - Multiply the value matrix by the attention pattern.  
   - Sum each column to represent the embedded word.  
   - Add this to the original embedding to capture a **contextually rich meaning**.

---

### **3. Multi-Head Attention**
- Follows the same steps as single-head attention.  
- Instead of using one head, we use **96 heads** (for GPT-3), each with its own Q, K, V matrices.  
- Each embedded word receives **combined changes (deltas) from all heads** to capture richer context.

---

### **4. Encoder and Decoder**
- **Encoder**: Allows all tokens to communicate with each other.  
- **Decoder**: Prevents past tokens from seeing future tokens; **masking** is applied to enforce this.

---

This structure provides a clear flow from embedding → attention → multi-head → encoder/decoder, which is essential for understanding LLMs from scratch.

If anyone want to understand further, i recommand to watch these two videos :

-   First video : https://www.youtube.com/watch?v=wjZofJX0v4M&t=1351s (To understand how LLM works exactly)
-   Second video : https://www.youtube.com/watch?v=kCc8FmEb1nY&t=6149s (Implementation from scratch using PyTorch with Andrej Karpathy) 