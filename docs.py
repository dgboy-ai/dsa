
documents = [
    # ==================================================
    # 1. ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING
    # ==================================================

    """Artificial Intelligence (AI) is the field of computer
    science concerned with building systems that perform tasks
    associated with human intelligence. These tasks include
    reasoning, planning, perception, language understanding,
    decision-making, and problem-solving. Machine Learning is a
    subset of AI that enables systems to learn patterns from data
    rather than relying entirely on manually programmed rules.""",

    """Supervised learning is a machine learning approach in which
    a model learns from labeled examples containing input features
    and expected outputs. Classification predicts discrete
    categories, such as whether an email is spam, while regression
    predicts continuous values, such as house prices. Common
    supervised algorithms include linear regression, logistic
    regression, decision trees, random forests, and support vector
    machines. Performance is evaluated using metrics appropriate
    to the prediction task.""",

    """Unsupervised learning discovers structure in data without
    predefined target labels. Clustering groups similar examples,
    dimensionality reduction compresses features while preserving
    useful information, and anomaly detection identifies unusual
    observations. K-means, DBSCAN, principal component analysis,
    and autoencoders are common techniques. Applications include
    customer segmentation, exploratory data analysis, and fraud
    detection.""",

    """Overfitting occurs when a model learns training examples
    too specifically, including noise that does not generalize
    to unseen data. Underfitting occurs when a model is too simple
    to capture important patterns. Generalization can be improved
    through suitable model complexity, regularization, validation,
    data augmentation, early stopping, and collecting representative
    training data. A model should be evaluated on data that was
    not used to train or tune it.""",

    """A neural network consists of interconnected computational
    units arranged into layers. Each neuron combines input values
    using learned weights and a bias, then applies an activation
    function. During training, backpropagation computes gradients
    of a loss function, and an optimizer such as stochastic
    gradient descent or Adam updates the parameters. Deep learning
    uses neural networks with multiple layers to learn increasingly
    complex representations.""",

    # ==========================================
    # 2. LLMs, TRANSFORMERS AND GENERATIVE AI
    # ==========================================

    """A large language model is a neural network trained on
    large collections of text or other data to learn statistical
    patterns in language. Many language models are trained to
    predict the next token given preceding tokens. At inference
    time, the model generates output by repeatedly selecting
    subsequent tokens. Model size, training data, architecture,
    inference settings, and post-training all influence behavior.
    Fluent output does not guarantee factual correctness.""",

    """Tokenization converts text into units called tokens before
    language-model processing. Depending on the tokenizer, tokens
    may represent whole words, word fragments, punctuation, or
    other character sequences. Token counts are not identical to
    word counts, and different tokenizers can encode the same text
    differently. Tokenization affects context-window usage, API
    cost, latency, and how text is split before embedding or
    generation.""",

    """A transformer is a neural network architecture that uses
    attention mechanisms to model relationships between tokens.
    Its components commonly include token embeddings, positional
    information, attention layers, feed-forward networks, and
    normalization. Unlike recurrent architectures, transformers
    can process many input positions in parallel during training.
    They underpin many modern language models, although their
    computational and memory requirements depend on sequence
    length, model dimensions, and implementation.""",

    """Self-attention allows each token representation to
    incorporate information from other permitted token positions.
    Input representations are projected into query, key, and value
    vectors. Attention scores measure query-key compatibility,
    typically scaled by the square root of the key dimension.
    Softmax converts scores into weights used to combine value
    vectors. Causal attention masks future positions during
    autoregressive language-model training and generation.""",

    """An embedding is a numerical vector representing an item
    such as a word, sentence, document, image, or code snippet.
    Learned embedding models map related inputs into a vector
    space where task-relevant relationships can be measured.
    Similarity is often estimated using cosine similarity or
    dot product. Embedding quality depends on the model, training
    objective, input format, domain, and intended downstream task.
    Vector proximity does not guarantee factual equivalence.""",

    """Fine-tuning adapts a pretrained model using additional
    training data for a particular task or domain. Full fine-tuning
    updates many or all model parameters, whereas parameter-efficient
    approaches such as LoRA train a smaller set of additional
    parameters. Fine-tuning can improve style, task behavior, or
    domain performance, but it does not automatically provide
    reliable access to changing external facts. Evaluation should
    test both desired behavior and regressions.""",

    # ==========================================
    # 3. SEMANTIC SEARCH, EMBEDDINGS AND RAG
    # ==========================================

    """Semantic retrieval finds documents based on meaning rather
    than requiring exact keyword overlap. A typical dense retrieval
    pipeline encodes documents into vectors, stores those vectors
    in an index, embeds an incoming query, and ranks documents by
    a similarity function. This can retrieve a document about
    account recovery for a query such as how to regain access to
    a locked profile. Quality depends on the embedding model,
    corpus coverage, chunking, indexing, and ranking strategy.""",

    """Cosine similarity measures the cosine of the angle between
    two nonzero vectors. It is calculated as the dot product of
    the vectors divided by the product of their magnitudes.
    Values closer to one indicate similar directions, zero
    indicates orthogonality, and negative values indicate opposing
    directions. Cosine similarity is frequently used in semantic
    search, but thresholds are model-dependent and should be
    calibrated on representative queries rather than assumed.""",

    """Chunking divides long documents into smaller passages before
    embedding and indexing. Small chunks can improve retrieval
    precision but may omit necessary context, while large chunks
    preserve more context but can dilute relevant information.
    Fixed-size chunking is simple, sentence-based chunking respects
    linguistic boundaries, and semantic chunking uses content
    changes to determine boundaries. Chunk size and overlap should
    be evaluated using retrieval quality, latency, and storage
    requirements.""",

    """A vector database stores vector representations and supports
    similarity search, often with metadata filtering and approximate
    nearest-neighbor indexes. Systems may use HNSW, IVF, or other
    indexing techniques to trade search speed, memory, and recall.
    Vector search can be combined with ordinary database filters
    for access permissions, document categories, languages, and
    timestamps. Index configuration should be tested against an
    exact-search baseline to measure lost recall.""",

    """Retrieval-Augmented Generation, or RAG, combines document
    retrieval with a generative language model. A typical workflow
    ingests documents, creates chunks, computes embeddings, stores
    them in an index, retrieves relevant passages for a query, and
    supplies those passages as context to the generator. RAG can
    make answers more grounded in private or current information,
    but it cannot guarantee correctness if retrieval misses evidence
    or the model misinterprets the retrieved material.""",

    """Hybrid search combines lexical retrieval with semantic
    retrieval. Lexical methods such as BM25 are effective for
    exact terms, rare identifiers, product codes, and names, while
    dense retrieval can match paraphrases and related concepts.
    The two result lists can be merged using methods such as
    reciprocal rank fusion or a learned ranking model. Hybrid
    retrieval is especially useful when a corpus contains both
    natural-language documents and technical terminology.""",

    """A reranker evaluates an initial set of retrieved candidates
    more precisely and reorders them by relevance to the query.
    A cross-encoder jointly processes the query and each candidate,
    allowing direct interaction between their text representations.
    Rerankers often improve top-ranked results but require additional
    computation for every candidate. A common architecture uses
    a fast retriever to obtain a small candidate set, followed by
    a reranker to select the best passages.""",

    """Retrieval evaluation measures whether relevant documents
    appear in search results. Recall at k measures the proportion
    of known relevant documents found among the top k results.
    Precision at k measures how many of those results are relevant.
    Mean reciprocal rank rewards retrieving the first relevant
    result near the top, while normalized discounted cumulative
    gain accounts for graded relevance and ranking position.
    A reliable evaluation set needs representative queries and
    human-checked relevance judgments.""",

    # ==========================================
    # 4. AGENTIC AI AND RELIABLE AI SYSTEMS
    # ==========================================

    """An AI agent is a system that uses a model to interpret a
    goal, select actions, and interact with tools or an environment.
    Depending on its design, an agent may maintain state, observe
    tool results, plan multiple steps, and revise its next action.
    Tool calling alone does not make a system reliable or fully
    autonomous. Production agents need bounded permissions,
    validated inputs, execution limits, error handling, and
    evaluation of complete task outcomes.""",

    """A multi-agent system coordinates multiple AI agents or
    specialized components to complete a task. Agents may divide
    work by role, exchange intermediate results, or independently
    evaluate proposed solutions. Coordination can improve
    specialization but introduces communication overhead,
    duplicated work, inconsistent assumptions, and additional
    failure modes. A single well-designed workflow is often
    preferable when a multi-agent design does not provide a
    measurable benefit.""",

    """Structured output constrains a language model's response
    to a defined schema, often using JSON fields with specified
    types and validation rules. Schema-constrained generation
    can simplify integration with APIs and databases. However,
    valid JSON does not guarantee that values are correct or
    safe. Applications should validate ranges, required fields,
    business rules, authorization, and consistency before
    executing consequential actions.""",

    """An AI reliability layer prevents model mistakes from
    automatically becoming product failures. It may include
    input validation, typed outputs, deterministic business
    rules, bounded tool execution, retries, timeouts, approval
    gates, and fallback behavior. Reliability should be measured
    across the complete workflow, including tool failures and
    incorrect model decisions, rather than inferred from model
    benchmark scores alone.""",

    """AI observability records enough information to diagnose
    system behavior during development and production. Useful
    signals include request latency, token usage, retrieval
    scores, selected documents, tool calls, validation failures,
    exceptions, and task success rates. Sensitive prompts and
    personal information require appropriate redaction and
    access controls. Traces should help developers reproduce
    failures without exposing secrets or unnecessarily retaining
    private user content.""",

    # ==========================================
    # 5. PYTHON AND SOFTWARE ENGINEERING
    # ==========================================

    """Python is a high-level programming language commonly used
    in automation, backend development, data analysis, machine
    learning, and AI applications. Its built-in collections include
    lists, tuples, dictionaries, and sets. Lists preserve order
    and allow modification, tuples are immutable sequences,
    dictionaries associate keys with values, and sets store unique
    elements. Selecting an appropriate collection can improve
    readability and algorithmic efficiency.""",

    """A Python dictionary is a mapping from hashable keys to
    values. It is useful for frequency counting, caching,
    indexing records by identifier, and representing structured
    data. Average-case lookup, insertion, and deletion are
    generally constant time, although performance can degrade
    under unusual collision conditions. Dictionaries preserve
    insertion order in modern Python, but insertion order does
    not mean keys are automatically sorted by their values.""",

    """Time complexity describes how an algorithm's resource
    requirements grow with input size. O(1) represents constant
    time, O(log n) logarithmic time, O(n) linear time, and O(n²)
    quadratic time. A single loop over n items is usually O(n),
    while two fully nested loops over n items are often O(n²).
    Complexity analysis helps compare algorithms independently
    of a particular computer's execution speed.""",

    """An application programming interface, or API, defines how
    software components communicate. A web API commonly exposes
    HTTP endpoints that accept requests and return responses.
    REST-style APIs frequently use GET to retrieve resources,
    POST to create or initiate operations, PUT to replace
    resources, PATCH to update selected fields, and DELETE to
    remove resources. Good APIs document schemas, status codes,
    authentication, errors, rate limits, and compatibility rules.""",

    """FastAPI is a Python framework for building web APIs using
    type annotations and request validation. Pydantic models
    describe and validate input and output data, while dependency
    injection can provide database sessions, authentication
    context, and shared services. SQLAlchemy provides tools for
    relational database access and object-relational mapping.
    Keeping routing, validation, business logic, and persistence
    responsibilities separate improves maintainability and testing.""",

    # ==========================================
    # 6. DATA STRUCTURES AND ALGORITHMS
    # ==========================================

    """A hash table stores key-value associations using a hash
    function to map keys to locations. It supports efficient
    average-case insertion, lookup, and deletion. Collisions occur
    when different keys map to the same location and are handled
    through strategies such as chaining or open addressing.
    Python dictionaries and sets use hash-table-based mechanisms.
    Keys used in hash tables must satisfy the language's hashing
    and equality requirements.""",

    """Binary search finds a target in a sorted sequence by
    repeatedly comparing the target with the middle element and
    discarding half of the remaining search interval. Its time
    complexity is O(log n), compared with O(n) for a linear scan.
    Binary search requires an ordering that supports valid
    comparisons and a carefully maintained interval invariant.
    Applying it to unsorted data without first establishing order
    can produce incorrect results.""",

    """A graph consists of vertices and edges representing
    relationships. Graphs may be directed or undirected, weighted
    or unweighted. Breadth-first search explores neighbors level
    by level and finds shortest paths in unweighted graphs, while
    depth-first search explores paths deeply before backtracking.
    Graph algorithms are used in navigation, dependency analysis,
    social networks, scheduling, and network routing.""",

    """Dynamic programming solves problems by reusing solutions
    to overlapping subproblems. Top-down dynamic programming
    combines recursion with memoization, while bottom-up
    dynamic programming fills a table iteratively. A valid
    recurrence relation, base cases, and state definition are
    essential. Common applications include Fibonacci computation,
    knapsack optimization, edit distance, and longest common
    subsequence. Dynamic programming is not appropriate when
    useful subproblem overlap or optimal substructure is absent.""",

    # ==========================================
    # 7. DATABASES AND DATA ENGINEERING
    # ==========================================

    """A relational database organizes data into tables with
    rows and columns. Primary keys uniquely identify records,
    while foreign keys express relationships between tables.
    SQL supports querying, inserting, updating, and deleting data.
    Normalization reduces certain forms of duplication and update
    anomalies. Indexes can accelerate queries but consume storage
    and may increase the cost of writes. Query plans help diagnose
    inefficient database operations.""",

    """Database transactions group operations into a logical unit
    that should satisfy ACID properties: atomicity, consistency,
    isolation, and durability. Atomicity prevents partial
    completion, consistency preserves defined constraints,
    isolation controls interference between concurrent
    transactions, and durability preserves committed changes.
    Isolation levels differ in the anomalies they permit.
    Transaction design is important for payments, inventory,
    account balances, and concurrent application workloads.""",

    """An ETL pipeline extracts data from source systems,
    transforms it into a suitable format, and loads it into a
    destination. ELT loads data before performing transformations
    within the destination platform. Data engineering pipelines
    may include schema validation, deduplication, type conversion,
    enrichment, and quality checks. Reliable pipelines need
    monitoring, retries, idempotency, lineage, and recovery
    procedures to handle partial failures and repeated execution.""",

    """Caching stores reusable results so that repeated requests
    can avoid expensive computation or remote access. Cache
    strategies include time-to-live expiration, least recently
    used eviction, and explicit invalidation. A cache improves
    performance when access patterns produce useful reuse, but
    stale values, memory pressure, and invalidation errors can
    cause correctness problems. Cache keys must include all
    inputs that materially affect the cached result.""",

    # ==========================================
    # 8. CLOUD, NETWORKING AND DISTRIBUTED SYSTEMS
    # ==========================================

    """Cloud computing provides computing, storage, networking,
    and managed services over a network. Infrastructure as a
    Service offers configurable infrastructure, Platform as a
    Service manages more of the application runtime, and Software
    as a Service provides a complete hosted application.
    Cloud architecture decisions involve availability, security,
    latency, scalability, operational effort, and total cost.
    Managed services reduce some operational work but do not
    remove responsibility for configuration and access control.""",

    """A container packages an application with its dependencies
    and runtime configuration into an isolated execution
    environment. Docker is widely used to build and run containers.
    Containers generally share the host operating-system kernel,
    unlike traditional virtual machines that run separate guest
    operating systems. Reproducible container images improve
    consistency across development and deployment environments.
    Secrets, network permissions, resource limits, and image
    vulnerabilities must still be managed carefully.""",

    """A distributed system consists of components that
    communicate across multiple machines or processes. Network
    delays, machine failures, partial connectivity, and concurrent
    operations complicate correctness. Replication can improve
    availability, while partitioning distributes storage or work.
    Distributed applications need clear consistency guarantees,
    timeouts, retry policies, idempotent operations, and
    observability. Retrying every failed operation without limits
    can amplify outages rather than resolve them.""",

    """A message queue decouples producers that publish work from
    consumers that process it asynchronously. Queues can absorb
    traffic bursts, enable background jobs, and improve isolation
    between services. Delivery guarantees may include at-most-once,
    at-least-once, or effectively-once processing under specific
    assumptions. Consumers should tolerate duplicate messages
    when redelivery is possible. Dead-letter queues, backpressure,
    retries, and message ordering policies support operations.""",

    # ==========================================
    # 9. CYBERSECURITY AND PRIVACY
    # ==========================================

    """Encryption transforms readable plaintext into ciphertext
    using a cryptographic algorithm and key. Symmetric encryption
    uses the same secret key, or closely related key material,
    for encryption and decryption. Asymmetric cryptography uses
    a public-private key pair for operations such as key
    establishment and digital signatures. Secure implementations
    depend on correct algorithms, key management, authenticated
    encryption where appropriate, and safe protocol design.
    Encryption does not by itself prevent every attack.""",

    """Cryptographic hashing maps input data to a fixed-length
    digest. A secure cryptographic hash is designed to make
    preimages and collisions computationally difficult to find.
    Hashing is not the same as encryption because a hash is not
    normally decrypted to recover its original input. Password
    storage should use dedicated password-hashing schemes such
    as Argon2id, scrypt, or appropriately configured bcrypt,
    with salts and suitable work factors rather than a fast
    general-purpose hash alone.""",

    """Authentication verifies who or what is requesting access,
    while authorization determines which actions that identity
    may perform. Authentication can use passwords, passkeys,
    tokens, or multi-factor methods. Authorization policies
    commonly implement role-based or attribute-based access
    control. Applications should enforce permissions on the
    server side, validate token expiry and audience, protect
    credentials, and apply least privilege. A valid login must
    not automatically grant unrestricted access to every resource.""",

    """Prompt injection is an attack in which untrusted text
    attempts to influence an AI model to ignore instructions,
    reveal protected information, or misuse available tools.
    The malicious text may arrive directly from a user or
    indirectly through retrieved documents, webpages, or files.
    Mitigations include treating retrieved content as untrusted
    data, separating instructions from evidence, limiting tool
    permissions, validating actions in deterministic code, and
    requiring approval for sensitive operations. No single
    prompt instruction guarantees complete protection.""",

    # ==========================================
    # 10. MATHEMATICS AND STATISTICS
    # ==========================================

    """Linear algebra studies vectors, matrices, linear
    transformations, and related structures. Vectors represent
    quantities or features, while matrices represent transformations
    or collections of values. Matrix multiplication combines
    compatible dimensions and is fundamental to neural-network
    layers. Dot products measure directional alignment, and
    eigenvectors describe directions preserved by particular
    linear transformations. Linear algebra underlies embeddings,
    optimization, computer graphics, and scientific computing.""",

    """Probability quantifies uncertainty using values between
    zero and one. Conditional probability describes the probability
    of an event given that another event has occurred. Bayes'
    theorem updates beliefs using prior probabilities and
    observed evidence. Probability distributions describe possible
    outcomes and their likelihoods. In machine learning, probability
    supports uncertainty estimation, classification, Bayesian
    inference, sampling, and statistical evaluation, although
    a model's predicted probabilities may require calibration.""",

    """A confidence interval is a procedure for estimating a
    population parameter using sample data. Under a frequentist
    interpretation, a 95 percent confidence procedure produces
    intervals that contain the true parameter in approximately
    95 percent of repeated samples under its assumptions.
    It does not generally mean that the fixed parameter has a
    95 percent probability of lying in one already computed
    interval. Interval validity depends on sampling, model
    assumptions, and the statistical method used.""",

    """Gradient descent minimizes a differentiable objective
    by repeatedly moving parameters in the direction opposite
    the gradient. The learning rate controls the update size.
    A rate that is too small can make optimization slow, while
    a rate that is too large can cause unstable updates or
    divergence. Stochastic gradient descent uses sampled
    examples or minibatches, and adaptive optimizers such as
    Adam adjust update scales using gradient statistics.
    Training behavior should be monitored using suitable metrics.""",

    # ==========================================
    # 11. PRODUCT, BUSINESS AND ECONOMICS
    # ==========================================

    """A minimum viable product is a limited version of a
    product designed to test important assumptions with real
    users. It should deliver enough value to generate meaningful
    feedback without implementing every planned feature.
    Teams can evaluate activation, retention, task success,
    willingness to pay, and user feedback to guide subsequent
    development. An MVP is not simply an unfinished product;
    it is an experiment designed to reduce uncertainty about
    a product's value and feasibility.""",

    """Product-market fit describes a situation in which a
    product satisfies a meaningful market need for a defined
    group of customers. Evidence may include repeated usage,
    retention, referrals, customer satisfaction, and sustainable
    willingness to pay. Early positive feedback alone may not
    establish fit because users can express interest without
    continuing to use or purchase a product. Teams should
    investigate user problems, competing alternatives, and
    measurable outcomes over time.""",

    """Unit economics evaluates the revenue and costs associated
    with one customer, transaction, or other defined business
    unit. Customer acquisition cost estimates the cost of
    acquiring a customer, while customer lifetime value estimates
    the economic value generated over the customer relationship.
    These estimates depend on assumptions about retention,
    margins, acquisition channels, and time horizons. A growing
    user base does not necessarily imply a sustainable business
    if each customer generates insufficient contribution margin.""",

    """Opportunity cost is the value of the best alternative
    forgone when a decision is made. If a company spends money
    on one project, it gives up the benefits that the same
    resources might have generated elsewhere. Opportunity cost
    helps compare hiring, infrastructure, research, and product
    investments even when their accounting expenses look similar.
    Good decisions consider both direct costs and realistic
    alternative uses of time, money, and resources.""",

    # ==========================================
    # 12. SCIENCE, COMMUNICATION AND GENERAL KNOWLEDGE
    # ==========================================

    """The scientific method is a structured approach to
    investigating questions through observation, hypothesis
    formation, testing, analysis, and revision. A useful
    hypothesis makes predictions that can be evaluated against
    evidence. Experiments should account for confounding factors,
    measurement error, sample selection, and reproducibility.
    Scientific conclusions are updated when stronger evidence
    becomes available. Correlation alone does not establish
    that one variable causes another.""",

    """Photosynthesis is the biological process by which plants,
    algae, and certain bacteria convert light energy into
    chemical energy. In oxygenic photosynthesis, light-dependent
    reactions generate energy-carrying molecules and release
    oxygen, while the Calvin cycle uses ATP and NADPH to fix
    carbon dioxide into organic compounds. The overall process
    supports food webs and contributes to the cycling of carbon
    through ecosystems. Photosynthetic efficiency depends on
    light, temperature, water availability, and other conditions.""",

    """Climate describes long-term patterns in temperature,
    precipitation, winds, and other atmospheric conditions,
    whereas weather describes short-term atmospheric states.
    Human activities, especially greenhouse-gas emissions from
    fossil fuel use and land-use change, are the primary driver
    of observed modern global warming. Climate projections
    depend on emissions scenarios and physical processes.
    Understanding uncertainty ranges is important, but uncertainty
    does not imply that all outcomes are equally likely.""",

    """Effective technical communication explains a problem,
    the reasoning behind a decision, and its practical implications.
    A useful technical document identifies its audience, defines
    unfamiliar terminology, separates facts from assumptions,
    and provides examples when they clarify difficult concepts.
    Engineers should document interfaces, failure modes, trade-offs,
    and operational procedures so that other people can maintain
    systems without depending entirely on undocumented knowledge.""",

    """Critical thinking involves evaluating claims using
    evidence, logical consistency, alternative explanations,
    and awareness of uncertainty. A reliable analysis distinguishes
    observed facts from assumptions, checks whether a source is
    credible, and considers evidence that could contradict an
    initial conclusion. Confirmation bias occurs when people
    favor information that supports existing beliefs. Explicit
    criteria and independent verification can improve decisions
    in research, engineering, business, and everyday life."""
]
