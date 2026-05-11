# Professional Experience

## Software Engineer (CRM Application) - TikTok Apr 2025 - Apr 2026
Technology: Java (Spring Boot) • RocketMQ • ElasticSearch • MySQL • Apache Thrift (RPC) • Groovy • Grafana • DDD
- Architected an efficient single-pass Elasticsearch strategy for 20M+ records by pre-calculating hierarchies and ownership
changes during indexing, eliminating round-trips and complex runtime math, enabling instant, multi-level data filtering
- Led a zero-downtime migration of 300K+ live records to a new data framework, managing the full lifecycle from solution
design to execution without interrupting service availability
- Architected a tag-based RocketMQ framework to standardise message pub/sub workflows and enforce strict logical isolation
across 4 production systems
- Optimised Thrift service performance by implementing a batch API, reducing network call complexity from O(N) to O(1)
- Increased forecast accuracy by orchestrating distributed updates across 7 microservices (Web, RPC, MQ) to automate value
correction and eliminate manual overrides
- Reduced core endpoint latency by 26% by implementing payload compression, multi-threaded local caching, and
Elasticsearch cluster tuning
- Owned end-to-end development of a key alerting feature for salespeople, from problem diagnosis to displaying alerts,
enabling them to maintain sales pipeline hygiene and increase sales forecasting accuracy
- Architected a pluggable upstream data adapter using Spring Boot Dependency Inversion, enabling a seamless transition to a
new data source with 100% availability and 0 modifications to core business logic
- Eliminated manual maintenance costs by replacing ad-hoc updates with an automated Hive-to-SQL pipeline, ensuring data
integrity across downstream applications

## Field Solution Architect (Full-Stack GenAI Applications) - Google Dec 2023 - Mar 2025
Technology: Python • TypeScript • Google Cloud • Firestore • Vector Search • LLM • Embeddings Model • Bash
- Engineered an API Gateway to manage routing for 20+ apps; integrated centralized authentication and user activity tracking
- Engineered an agentic multimodal (text and image) Retrieval-Augmented Generation system for a chatbot application, that
achieved a 3-second latency SLO and 90%+ accuracy in answering user questions
- Engineered an LLM evaluation and monitoring pipeline on Vertex AI Pipeline to ensure stability throughout the development
lifecycle, incorporating key metrics such as faithfulness, accuracy, and completeness

## Software Engineer (Deployment Platform) - ByteDance Jun 2022 - Nov 2023
Technology: TypeScript (NodeJS, ReactJS) • FaaS • MySQL • Apache Zookeeper • Grafana
- Engineered a CICD deployment system to streamline and automate deployment processes throughout the organization,
leveraging in-house cloud services, and boosting developers’ productivity by allowing them to focus on core business logic
- Ensured system stability with rigorous testing culture, with above 90% code coverage, staging environment testing, manual
QA testing, and canary release deployment
- Implemented a backup feature for a large-scale micro-frontend project with 100+ projects, ensuring smooth execution
without impacting the project’s production deployment
- Developed an Infrastructure-as-code (IAC) provider layer to support growing demand of IaaS architecture, providing CRUD
capability for frontend and backend deployment
- Collaborated with multiple teams across different countries to release our product to the USA region and devised a plan to
delegate the release process workload to the local team
- Automated compliance process of product source code in CI pipeline, eliminating manual cost of 1 man-day every 2 weeks
- Led web server upgrade campaign, automating the entire process from testing to upgrade, freeing 1 man-day for every web
server upgraded. The process was closely monitored with Grafana and in-house traffic shadowing tool