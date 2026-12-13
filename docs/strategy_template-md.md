---
to: "GlobalTech Retail Leadership Team"
from: "Hisham A., Junior AI Consultant, NexusGen AI"
cc: "Marcus Chen, Senior AI Solutions Architect"
date: 2026-12-13 
subject: "Transition Strategy for Generative AI Customer Support"
---

# STRATEGY MEMO: GlobalTech Retail Multi-Lingual Chatbot Upgrade
*Instruction for Consultant: Please complete the following sections based on the
project requirements outlined by Marcus. Replace the bracketed text with your
analysis.*

## Section 1: Why Generative AI (Compare Generative vs Discriminative)

<!--Requirement: FNR-01-->

Discriminative AI models are trained for the purpose of classifying input data to
pre-specified categories, in essence, mapping each input data set to a label
based on the probabilities captured in training phase. Accordingly, using such
models for the purposes of CRM chatbot, especially multilingual ones, implies a
very strict (narrow) window of possible responses that customers will receive
from their messages. It also requires maintenance of multilingual datasets in
the knowledge bases that feed those bots, which is costly to keep current and
accurate.

On the other hand, generative AI models, have the inherit capability to generate
data sets from their input, with output that is shaped by outputs, and
contextually relevant to the information feed. Hence, the can enables:
  1. Translation of knowledge-base data to any language the model supports
  1. Adaptable chat capabilities that go beyond presenting options to the user
     to select from and route the chat through.
These capabilities, when enabled with the proper configuration and tuning, allow
for scaling the support bots capabilities without redundancy in knowledge-base
data, and can create a feedback loop that provides scaling also to the
knowledge-base as customer feedback and engineers' solutions are introduced to
support cases.

## Section 2: Prompting Strategy (Explain Negative Prompting)

<!--Not an assignment requirement-->

Some concerns might be risen about the safety considerations of using an AI
model that has output that is not constrained by a given list of return values
like how discriminative models behalf, and could potentially respond to
customers' behaviours in a way that could harm the company goodwill and brand
name. Such concerns are totally understood, but learning about how such models
are restrained is essential to understand how they are used in such a
customer-facing context.

To ensure the models will behalf as desired, negative prompting shall be used
extensively, yet responsibly to guardrail the model outputs within a desirable
scope. In negative prompting, we specify, in detail and without any ambiguity,
to the model how it should behave and what it should _not_ say. For example,
"never use profanity or racial discrimination or insinuate to such things" is
an example of a negative prompt that set a clear contextual boundary to not cross
during any conversation where that prompt is pre-injected before the customer
interaction with the model.

## Section 3: Evaluation Plan (When to use BLEU score vs Human-in-the-loop)

<!--FNR-02-->

For the purposes of enriching the customer experience, the new architecture makes
distinction of two capabilities: chat and translation.

As for translation, this capability can be quantitatively measured via the BLEU
(Bilingual Evaluation Understudy) which measures the quality of AI translation
by comparing machine-generated text with human reference translations.
Accordingly, we shall implement a pipeline to measure the quality of AI outputs
against a sample dataset to ensure the AI models are optimally tuned for
translating information from knowledge-bases to the customer's language of
discourse.

Second, for the chat capability, the model will be fine-tuned to desirable tone
and style through human-in-the-loop (HITL) training. With A/B testing, different
outcomes from different approaches can be compared to guide the model's
behaviour to the adequate one required by the business. While the BLEU metric is
valid to measure the translation quality, it can fall short on measuring the
quality of chat outputs as the former requires reference translations to compare
against, the latter requirements human feedback that is more subjective that
translation decisions which are more restrained by linguistic rules.
