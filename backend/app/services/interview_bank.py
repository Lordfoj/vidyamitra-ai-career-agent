INTERVIEW_BANK = {

    "ai_engineer": [
        "You are training a deep neural network in PyTorch and notice the gradients are vanishing despite using ReLU activations; how do you systematically debug and resolve this architecture issue?",
        "Design a highly scalable serving infrastructure using TensorFlow Serving or TorchServe for a real-time computer vision model with strict sub-50ms latency requirements.",
        "Explain your strategy for implementing distributed training across multiple GPU nodes for a transformer model.",
        "How do you handle severe data imbalance in a multi-class deep learning classification problem when simple class weighting and SMOTE fail to generalize in production?",
        "Walk me through the mathematical design and implementation of a custom loss function in TensorFlow for a specialized ranking algorithm where standard cross-entropy is insufficient.",
        "Describe how you would optimize a complex PyTorch model's memory footprint and inference speed for deployment on resource-constrained edge devices using quantization and pruning.",
        "How would you design an active learning and data drift detection pipeline in Python to continuously update a production machine learning model with minimal human labeling?",
        "Your deep learning model suffers from severe catastrophic forgetting when fine-tuned on new sequential data; what architectural or algorithmic changes do you implement to mitigate this?"
    ],

    "data_scientist": [
        "Given a massive out-of-memory dataset how would you design a data pipeline using Python and Pandas or Dask?",
        "Explain how you would detect and mitigate temporal data drift in a production ML model.",
        "How would you design a robust A/B testing framework with skewed long-tail distributions?",
        "Design a robust imputation strategy using Python for a dataset where data is Missing Not at Random (MNAR) and the missingness itself is highly correlated with the target variable.",
        "How do you leverage advanced NumPy broadcasting, strides, and vectorization techniques to optimize a custom, computationally heavy distance metric algorithm that is currently a bottleneck?",
        "Describe your approach to causal inference and estimating the Average Treatment Effect (ATE) when a randomized controlled trial is impossible, relying entirely on biased observational data.",
        "Walk me through the architecture of a scalable, real-time anomaly detection system for streaming financial transaction data utilizing both statistical thresholds and unsupervised ML techniques.",
        "You have a dataset with extreme multi-collinearity and need to build a highly interpretable predictive model for a heavily regulated industry; walk me through your feature engineering and selection process."
    ],

    "backend_developer": [
        "Design a globally distributed REST API architecture focusing on database replication and latency optimization.",
        "Explain how to perform zero-downtime database schema migration in production.",
        "How would you design an idempotent API endpoint for a payment system?",
        "How do you isolate and resolve a complex distributed deadlock scenario in a microservices architecture that relies on multiple synchronous calls across disparate relational databases?",
        "Your REST API is experiencing intermittent 502 Bad Gateway errors under peak load; walk me through your deep-dive debugging process from the reverse proxy down to the Docker container threads.",
        "Describe how you would architect a caching layer using Redis or Memcached to alleviate severe database load while strictly managing cache invalidation, eventual consistency, and cache stampedes.",
        "Design a dynamic rate-limiting algorithm for a multi-tenant backend system that aggressively penalizes noisy neighbors without degrading the latency or performance for standard tenants.",
        "Walk me through the design of an asynchronous, message-driven backend architecture using Kafka or RabbitMQ to reliably process, order, and acknowledge millions of concurrent background jobs."
    ],

    "frontend_developer": [
        "How would you design state management in a large scale React application to avoid unnecessary re-renders?",
        "Explain how you would optimize the critical rendering path of a heavy React application.",
        "How would you implement an accessible infinite scrolling UI component?",
        "Your complex JavaScript single-page application is suffering from severe, creeping memory leaks in production; walk me through your exact debugging process using browser developer tools and heap snapshots.",
        "Design a micro-frontend architecture using React and Webpack Module Federation, detailing exactly how you handle shared library dependencies, routing, and cross-application state communication.",
        "Explain how you implement highly complex, responsive, and cross-browser compatible layouts using advanced CSS Grid and Flexbox techniques without relying on any external UI frameworks or grid systems.",
        "Walk me through your comprehensive strategy for securely handling authentication tokens (JWTs), managing session state, and preventing XSS/CSRF attacks in a modern React frontend.",
        "How do you design a Progressive Web App (PWA) with robust offline capabilities, complex Service Worker caching strategies (e.g., stale-while-revalidate), and reliable background synchronization?"
    ],

    "devops_engineer": [
        "Design a CI/CD pipeline supporting zero downtime deployments.",
        "How would you debug cascading pod failures in Kubernetes?",
        "Explain how you would design centralized logging and tracing for containerized microservices.",
        "Walk me through your disaster recovery strategy and the exact procedural steps for completely restoring a failed production Kubernetes cluster state, including its stateful persistent volumes.",
        "How do you implement security and compliance strictly as code within a CI/CD pipeline, ensuring Docker images are vulnerability-scanned, cryptographically signed, and immutable before reaching production?",
        "Describe your approach to managing infrastructure state files and injecting secrets securely when using Infrastructure as Code (IaC) tools across multiple distributed teams and cloud environments.",
        "A critical Linux production server is completely unresponsive to standard SSH connections and is dropping packets; walk me through your out-of-band debugging, diagnostics, and recovery procedures.",
        "How would you design an intelligent, context-aware alerting system that minimizes on-call alert fatigue while ensuring critical, cascading system anomalies are immediately escalated?"
    ],

    "cloud_engineer": [
        "Design a multi-region active-active cloud architecture on AWS.",
        "Explain how you would migrate a monolithic application to serverless architecture.",
        "How would you optimize cloud infrastructure costs in a large production system?",
        "How do you architect a secure, strictly isolated multi-tenant SaaS environment within a single cloud provider, ensuring impenetrable network and IAM boundaries between competing tenants?",
        "Design a highly resilient hybrid-cloud network architecture securely connecting a legacy on-premises data center to AWS or Azure using Direct Connect/ExpressRoute paired with redundant IPsec VPNs.",
        "How do you implement a robust, centralized Identity and Access Management (IAM) lifecycle and Role-Based Access Control (RBAC) for thousands of ephemeral cloud resources and automated service accounts?",
        "Describe your approach to securing highly sensitive data at rest and in transit across a complex cloud architecture, including strict key management, hardware security modules (HSM), and automatic key rotation.",
        "Walk me through the architectural design of a fully automated, serverless data pipeline to reliably ingest, buffer, process, and store millions of IoT telemetry messages per second."
    ],

    "cybersecurity_analyst": [
        "Describe how you would hunt an advanced persistent threat in a corporate Linux environment.",
        "Explain how you would design a PKI infrastructure for microservices.",
        "How would you respond to a zero-day vulnerability affecting your infrastructure?",
        "Explain your strategy for securely bypassing a highly configured Next-Generation Firewall (NGFW) with deep packet inspection and SSL decryption during a sanctioned red team engagement.",
        "Design a comprehensive SIEM architecture that reliably ingests high-volume logs from cloud providers, firewalls, and endpoint detection systems, utilizing heuristic analysis to detect lateral movement.",
        "How do you perform an in-depth forensic memory analysis and reverse engineering on a sophisticated piece of fileless malware discovered actively running in a compromised server's RAM?",
        "Describe the specific cryptographic implementation vulnerabilities you would look for when auditing a custom authentication protocol, focusing on initialization vectors, entropy, and padding oracles.",
        "Walk me through your exact approach to securing a CI/CD pipeline against sophisticated supply chain attacks, ensuring absolute integrity of the code from the developer's commit to the production deployment."
    ],

    "network_engineer": [
        "Design a Spine-Leaf data center network architecture.",
        "Explain how you would debug intermittent packet loss across a WAN.",
        "How would you design QoS policies for real-time voice traffic?",
        "How do you architect and enforce granular micro-segmentation policies within a highly virtualized data center utilizing distributed stateful firewalls and Software-Defined Networking (SDN)?",
        "A critical OSPF enterprise network has suddenly segmented into multiple isolated routing domains due to a massive LSA flood; how do you immediately isolate, debug, and stabilize the topology?",
        "Design a robust, high-throughput VPN architecture leveraging IPsec, GRE tunnels, and dynamic routing protocols to securely and dynamically connect dozens of remote sites with fluctuating IP addresses.",
        "How do you comprehensively mitigate the risks of broadcast storms, Spanning Tree Protocol (STP) topology changes, and unauthorized rogue DHCP servers in a massive, legacy campus switching environment?",
        "Walk me through the design, high-availability configuration, and stateful failover mechanisms of a perimeter firewall cluster implementing NAT, deep packet inspection, and terminating multiple DMZs."
    ]

}