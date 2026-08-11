# FastAPI Learning & Practice 🚀

A hands-on repository for learning and practicing **FastAPI** from fundamentals to production-grade backend development.

This repository contains practical implementations, experiments, and projects built while learning FastAPI and modern backend engineering.

---

## 🎯 Goals

The goal of this repository is to build a strong understanding of **FastAPI and production backend development**.

### Core Goals

- Learn FastAPI fundamentals
- Build REST APIs
- Work with Pydantic
- Understand dependency injection
- Integrate PostgreSQL
- Use SQLAlchemy
- Implement authentication and authorization
- Write unit and integration tests
- Implement caching with Redis
- Understand asynchronous programming
- Build production-ready project structures
- Understand microservices architecture
- Work with messaging and event-driven systems
- Learn backend system design
- Prepare FastAPI applications for deployment

---

# 🧠 Topics Covered

## 1. FastAPI Fundamentals

- FastAPI application setup
- Routing
- Path parameters
- Query parameters
- Request body
- Response models
- HTTP methods
- HTTP status codes
- Swagger / OpenAPI
- Error handling
- Exception handling

---

## 2. Pydantic

- Request validation
- Response validation
- Pydantic models
- Nested models
- Optional fields
- Default values
- Custom validation
- Serialization
- `model_dump()`

Example:

```python
from pydantic import BaseModel


class TodoRequest(BaseModel):
    title: str
    description: str
    priority: int
```

---

## 3. Dependency Injection

- `Depends()`
- Database dependencies
- Authentication dependencies
- Reusable dependencies
- Dependency hierarchy
- Dependency overrides for testing

Example:

```python
from fastapi import Depends


def get_db():
    ...


@app.get("/todos")
def get_todos(db=Depends(get_db)):
    ...
```

---

# 🗄️ Database Engineering

## DBMS

- Relational databases
- Primary keys
- Foreign keys
- Constraints
- Relationships
- One-to-One
- One-to-Many
- Many-to-Many
- Normalization
- Denormalization
- ACID
- Transactions
- Isolation levels
- Locks
- Deadlocks
- MVCC

## SQL

- SELECT
- WHERE
- JOINs
- GROUP BY
- HAVING
- ORDER BY
- Subqueries
- CTEs
- Window functions
- Aggregations
- Transactions
- `EXPLAIN`
- `EXPLAIN ANALYZE`

## PostgreSQL

- Database and schema
- Tables
- Constraints
- Indexes
- B-Tree indexes
- Composite indexes
- JSONB
- Full-text search
- Connection pooling
- Query planner
- Query optimization

## SQLAlchemy

- ORM
- Models
- Sessions
- CRUD operations
- Relationships
- Transactions
- Lazy loading
- Eager loading
- Async SQLAlchemy
- Repository pattern

## Alembic

- Database migrations
- Revisions
- Upgrade
- Downgrade
- Schema evolution

---

# 🔐 Authentication & Authorization

- Password hashing
- JWT authentication
- Access tokens
- Refresh tokens
- OAuth2
- Role-Based Access Control (RBAC)
- Permissions
- Multi-tenancy

Typical architecture:

```text
Client
   ↓
FastAPI
   ↓
Authentication
   ↓
Authorization
   ↓
Service Layer
   ↓
Database
```

---

# ⚡ Async Programming

- `async`
- `await`
- `asyncio`
- Async database operations
- Async HTTP clients
- Concurrent I/O
- Background processing

---

# 🧪 Testing

- Pytest
- Unit testing
- Integration testing
- API testing
- Mocking
- Test databases
- Dependency overrides
- Test coverage

Example:

```bash
pytest
```

---

# 🏗️ Production Backend Architecture

- Layered architecture
- Service layer
- Repository pattern
- Dependency injection
- Configuration management
- Environment variables
- Logging
- Error handling
- API versioning
- Pagination
- Filtering
- Rate limiting
- Caching
- Health checks
- Observability
- Clean architecture
- Modular monolith

---

# ⚡ Redis

Redis will be explored for:

- Caching
- Session management
- Rate limiting
- Pub/Sub
- Distributed locks
- Temporary data storage

Architecture:

```text
FastAPI
   ↓
Redis Cache
   ↓
PostgreSQL
```

---

# 🧩 Microservices

Topics:

- Service boundaries
- Service-to-service communication
- API Gateway
- Database per service
- Event-driven architecture
- Fault tolerance
- Distributed systems

Example:

```text
                 API Gateway
                      |
          ┌───────────┼───────────┐
          ↓           ↓           ↓
      User Service  Order Service  Payment Service
        FastAPI       FastAPI        FastAPI
          ↓             ↓              ↓
       Database      Database       Database
```

---

# 📨 Messaging & Event Streaming

Kafka concepts:

- Producer
- Consumer
- Topic
- Partition
- Consumer Group
- Event streaming
- Event-driven architecture
- Asynchronous communication

Example:

```text
Order Service
      ↓
    Kafka
      ↓
 ┌────┴─────┐
 ↓          ↓
Payment   Notification
Service     Service
```

---

# 🐳 Docker

- Dockerfile
- Images
- Containers
- Networks
- Volumes
- Docker Compose
- Multi-stage builds
- Environment configuration
- Containerized FastAPI applications

Example:

```bash
docker build -t fastapi-app .
docker run -p 8000:8000 fastapi-app
```

---

# ☸️ Kubernetes

Kubernetes will be covered from a backend-engineer perspective.

- Pods
- Deployments
- Services
- ConfigMaps
- Secrets
- Ingress
- Health checks
- Scaling
- Rolling deployments
- Horizontal Pod Autoscaling

The focus is understanding how backend services are deployed and managed in production.

---

# ☁️ Cloud & Deployment

- Azure / AWS fundamentals
- Compute
- Storage
- Managed databases
- Container registries
- Secrets management
- Networking
- Deployment strategies

---

# 🔄 CI/CD

- Git
- GitHub
- GitHub Actions
- Automated testing
- Docker builds
- Container registry
- Deployment
- Rollbacks

---

# 📊 Observability

- Structured logging
- Metrics
- Distributed tracing
- Prometheus
- Grafana
- OpenTelemetry
- Error tracking
- Health checks

---

# 📐 System Design

- Scalability
- Load balancing
- Caching
- Database scaling
- Read replicas
- Replication
- Sharding
- Message queues
- CAP theorem
- Consistency
- Availability
- Fault tolerance
- High availability
- Event-driven architecture
- Distributed systems

---

# 📁 Recommended Project Structure

Production-oriented FastAPI applications can follow a structure like:

```text
app/
│
├── main.py
│
├── api/
│   ├── routes/
│   └── dependencies.py
│
├── core/
│   ├── config.py
│   ├── security.py
│   └── logging.py
│
├── models/
│
├── schemas/
│
├── services/
│
├── repositories/
│
├── database/
│   ├── session.py
│   └── base.py
│
└── tests/
```

The exact structure can change depending on the project requirements.

---

# 🛠️ Local Development

## Prerequisites

- Python 3.12+
- Git
- `uv`
- PostgreSQL
- Docker (when required by a project)

## Install Dependencies

This repository uses `uv` for Python dependency management.

```bash
uv sync
```

## Run FastAPI

```bash
uv run uvicorn main:app --reload
```

API:

```text
http://127.0.0.1:8000
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# 🚀 Learning Projects

The repository will contain practical projects covering areas such as:

- Basic FastAPI APIs
- Todo CRUD API
- PostgreSQL integration
- SQLAlchemy CRUD
- Authentication API
- JWT and RBAC
- Multi-tenant backend
- API testing
- Redis caching
- Async FastAPI
- Background jobs
- Microservices
- Kafka-based event-driven systems
- Production-grade backend architecture

---

# 🎯 Final Objective

Build the skills required to develop:

```text
Production-Grade Backend
        +
AI / LLM Applications
        ↓
FastAPI
PostgreSQL
SQLAlchemy
Redis
Docker
Microservices
Kafka
Testing
System Design
LLM APIs
RAG
Agents
```

The ultimate goal is to become a **Backend + AI/LLM Engineer** capable of designing, developing, testing, deploying, and maintaining production-grade applications.

---

## 🚧 Status

This repository is actively being developed as part of my FastAPI and backend engineering learning journey.

New concepts and practical projects will be added progressively.

---

## 💡 Learning Approach

> Learn → Build → Break → Debug → Improve → Repeat
