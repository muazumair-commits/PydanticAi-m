README.md
PydanticAI – Multi-Agent Booking System (Gemini API)

PydanticAI is a modular, multi-agent orchestration system designed to automate onboarding, service validation, and appointment booking.
The system uses Google Gemini API as its inference engine, powering every agent (Orchestrator, Onboarding, Booking, Validators).

The architecture is intentionally modular, allowing each agent to operate independently while the Orchestrator coordinates tasks based on user intent.



Core Features

Gemini-powered Multi-Agent Orchestration

Hierarchical Validation System

Phone validation

Email validation

Dynamic Service Retrieval from Google Sheets or databases

Automated Appointment Booking

Strict JSON responses for structured data flow

🧩 Architecture Overview
User Query
   |
   v
[ Orchestrator (Gemini) ]
     |-------------------------------|
     |                               |
     v                               v
[ Onboarding Agent ]           [ Booking Agent ]
     |                               |
     |------ Validation Agents -------|
     |
     v
→ Verified Profile → Service Fetch → Appointment Write
🧠 Agents
1. Orchestrator Agent

Detects user intent

Routes to onboarding or booking flows

Maintains session context

Calls Gemini with system-level orchestration prompts

2. Onboarding Agent

Collects name, email, phone

Calls validation sub-agents

Ensures the profile is clean before booking continues

3. Validation Agents

Phone Validator:

Normalizes country code

Ensures regex + format

Email Validator:

Syntax validation

Detects invalid domains

4. Booking Agent

Retrieves available services

Validates availability

Creates booking entries using strict JSON schema

Each agent has its own system prompt enforcing:

Identity

Responsibilities

Accepted inputs

Output schema (JSON)

📁 Data Storage Schema
Services Table
service_id	name	price	duration_minutes	category
Appointments Table

| appointment_id | user_name | email | phone | service | date | time | status

📄 License

MIT License.
