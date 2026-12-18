# Week 5 — AI Business Workflows

- OFFICIAL BOOTCAMP ROADMAP

Our focus changes from building a working AI integration to building an
AI-powered business process.

## What We'll Learn

**Topic** **What we'll practice**

1. AI Workflow Design Connecting application components
2. Multi-Step Processing Extract → Classify → Store
3. Cost Awareness Tokens, pricing, and caching
4. Security Prompt injection and input validation

## Our Week 5 Project

### AI Lead Qualification Tool

The application accepts a potential customer's inquiry and uses AI to determine:

- Interest level
- Urgency
- Product fit
- Recommended follow-up Our goal is to transform an incoming inquiry into useful
  business information.

### Lesson 1 — AI Workflow Architecture

Here's the architecture described in our roadmap:

**INPUT** Customer submits a lead inquiry

**AI** Analyzes interest, urgency, and fit

**VALIDATION** Checks the AI output

**DATABASE** Stores the qualified lead

**USER** Sales representative reviews results

Notice something, Partner? You've already built most of these individual
components during Weeks 3 and 4!

Now we'll learn to connect them into a complete business workflow. Mr. **Yellow
Notebook** 📒 AI Business Workflow: A sequence of automated operations that
combines AI analysis, validation, data storage, and business actions to
accomplish a useful task.

### Step 1 — Our First Practical Task

Before writing any code, we'll design the workflow.

Consider a manufacturer receiving this inquiry: "We're planning to purchasen
three CNC machining centers next month. Can someone contact us with pricing and
availability?"

Our Lead Qualification Tool needs to process this inquiry and produce useful
information for a sales representative.

We will be using to pretext of an AI integration company, which will implement
AI to help with processing possible customer inquiries.

### Step 2 — Define the business services

Our fictional AI integration company needs a defined set of services so the AI
can evaluate whether a prospective customer's needs align with what we offer.

I propose:

- Business workflow automation
- AI-powered customer support
- Document processing and data extraction
- AI-powered business assistants
- AI integration with existing software systems Example customer inquiry "We
  receive hundreds of invoices every week and manually enter their information
  into our accounting system. Can AI automate this process?"

This would be a good product fit because our company offers document processing
and workflow automation.

Our first design principle: AI evaluates customer inquiries against defined
business capabilities, rather than inventing capabilities.

Do these five services adequately represent our fictional company?

Exactly. They provide a broad range of services while maintaining a common
technical domain.

## **Step 3 — Design the qualification criteria**

Building upon the classification and structured outputs we learned in Week 4,
our AI will evaluate four things:

| Output                   | Proposed values                |
| ------------------------ | ------------------------------ |
| Interest level           | Low, Medium, High, Unknown     |
| Urgency                  | Low, Medium, High, Unknown     |
| Service fit              | Poor, Partial, Strong, Unknown |
| Follow-up recommendation | Short, actionable text         |

### **Example AI output**

**Lead qualification results**

Customer inquiry about automating invoice processing

Interest level: _High_

Urgency: _Unknown_

Service fit: _Strong_

**Follow-up recommendation**

Schedule a discovery call to discuss invoice volume, accounting software and
project requirements.

Notice that I included `Unknown` as a classification option. This prevents the
AI from being forced to guess when insufficient information is provided.

### **Your first design task**

What information should we collect from a prospective customer before submitting
their inquiry to the AI?

Think in terms of input fields, as you would when designing a Django model.

That's an excellent real-world observation from your GE experience. Disclosing a
budget can influence a supplier's quotation.

Our AI should never interpret an undisclosed budget as a lack of interest.

## **Step 4 — Database design**

We've established three logical groups of data:

| Contact information | Lead inquiry             | AI analysis              |
| ------------------- | ------------------------ | ------------------------ |
| Name                | Service interest         | Interest level           |
| Company             | Request description      | Urgency                  |
| Email               | Estimated budget         | Service fit              |
| Phone               | Implementation timeframe | Follow-up recommendation |
| Contact preference  | Submission date          | Analysis date            |

My recommendation is to keep the AI analysis separate from the original inquiry
so that we preserve the customer's original information and support future
reanalysis.

### **Your next design task**

Using what you learned about database relationships and Django models in Week 3,
how would you organize these three groups into database tables?

Three tables connected using foreign keys.

## **Proposed database relationships**

**Contact**

PK — contact_id

Name, company, email, phone, contact preference

One-to-many

**LeadInquiry**

PK — inquiry_id

FK — contact_id

Service interest, description, budget, timeframe, submission date

One-to-many

**LeadAnalysis**

PK — analysis_id

FK — inquiry_id

Interest level, urgency, service fit, recommendation, analysis date

I recommend one-to-many relationships because:

- A contact may submit multiple inquiries.
- An inquiry may be analyzed multiple times, preserving its analysis history.

## **Step 5 — Project setup**

Let's create our new Django project inside the existing Bootcamp repository:

```
Week5/
└── ai_lead_qualification/
```

We'll continue using our shared `.venv`.

Create the Django project and an application named `leads`. Then we'll begin
designing your models.

Let's begin implementing our database design.

## **Step 6 — Django models**

Start with the `Contact` model in `leads/models.py`.

| Field                      | Suggested field type    |
| -------------------------- | ----------------------- |
| `contact_id`               | AutoField (primary key) |
| `name`                     | CharField               |
| `company_name`             | CharField               |
| `email`                    | EmailField              |
| `phone`                    | CharField               |
| `preferred_contact_method` | CharField with choices  |

For the contact method, I suggest Email, Phone and Text.

Remember to register `leads` in `INSTALLED_APPS` if you haven't already.

Write your `Contact` model and share it with me for review before moving on to
`LeadInquiry`.

# **Step 7 — AI Workflow Design**

An AI workflow is a coordinated sequence of operations that uses AI to
accomplish a business objective.

## **Our application workflow**

1

**Receive customer inquiry**

Validate and save original inquiry

2

**Prepare AI input**

Extract only relevant qualification data

3

**Call AI**

Evaluate the business opportunity

4

**Validate AI output**

Verify required fields and allowed classifications

5

**Store analysis**

Create LeadAnalysis record

6

**Display results**

Present findings to the sales team

Notice that AI is responsible for only one operation. Our application controls
the rest of the workflow.

This is a fundamental concept in business AI integration.

## **Architecture decision**

Thinking back to our Week 3 application architecture, which layer should
coordinate these six operations: the view, service, or repository layer?
