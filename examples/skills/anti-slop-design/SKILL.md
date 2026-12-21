---
name: anti-slop-design
description: Audit, design, or implement web interfaces that avoid generic AI-generated visual patterns. Use when building or refreshing websites, landing pages, dashboards, or product UI; preserve intentional brand conventions and choose visual decisions from the product context rather than defaulting to fashionable templates.
---

# Anti-Slop Design

Create interfaces with a clear, product-specific visual point of view. The goal is not to ban fashionable techniques; it is to stop using them as unexamined defaults.

## Operating principles

1. **Start with the product, not a style preset.** Establish the audience, primary user task, content, brand constraints, product maturity, and implementation context before choosing a visual direction.
2. **Inspect before replacing.** Read the existing code, design tokens, components, assets, and responsive behavior. Preserve deliberate brand decisions and working patterns. Do not redesign unrelated areas.
3. **Make every visual choice earn its place.** Color, type, spacing, imagery, motion, borders, shadows, and layout should improve comprehension, identity, hierarchy, or usability.
4. **Prefer specificity over decoration.** Use real product content, meaningful data, domain-relevant imagery, and purposeful interface details. Avoid filler copy, arbitrary charts, decorative UI, and fake functionality.
5. **Do not mistake novelty for quality.** A restrained, familiar interface can be the right answer. Distinctiveness comes from coherent decisions, not from adding visual effects.

## Anti-pattern audit

Treat these as warning signs, not absolute prohibitions. Keep an element when the product context gives it a clear reason.

- Purple/blue gradient backgrounds, gradient text, neon glows, and blurred color orbs used as an automatic "AI/SaaS" identity.
- A giant centered hero with a vague slogan, pill-shaped eyebrow, two generic CTA buttons, and decorative dashboard mockup unrelated to the product.
- Repeated grids of identical rounded cards where a simpler list, table, editorial layout, or direct content hierarchy would work better.
- Excessive glassmorphism, translucent panels, giant corner radii, soft shadows, and floating blobs without a functional or brand rationale.
- Generic sans-serif typography at a few oversized weights, with no meaningful typographic hierarchy or editorial character.
- Fake testimonials, invented metrics, meaningless badges, placeholder logos, fabricated customer counts, and stock imagery that misrepresents the product.
- Motion that distracts, scroll-jacking, gratuitous parallax, hover-only information, and animation that harms reduced-motion users.
- Inconsistent spacing, arbitrary colors, one-off component styles, and visual effects that bypass the existing design system.
- Responsive layouts that merely shrink desktop content instead of rethinking hierarchy and interaction for small screens.

## Workflow

### 1. Understand the context

Identify:
- What the product does and who uses it.
- The most important action or information on this page.
- The product's existing brand, visual language, and design constraints.
- Available content, assets, data, and existing components.
- Target devices, accessibility requirements, and supported browsers.

If important context is missing, make conservative assumptions and state them. Ask only when the missing decision materially changes the design.

### 2. Audit the current interface

Inspect relevant routes, components, styles, tokens, assets, and responsive states. Record:
- What already works and should remain.
- The most visible generic or inconsistent patterns.
- Usability, hierarchy, accessibility, and responsive problems.
- Which changes have the highest impact for the smallest scope.

Do not label a design "AI-generated" based on appearance alone. Describe observable problems and their effects.

### 3. Choose a visual direction

Write a short direction before implementation. Ground it in the product and content. Consider:
- A deliberate palette with semantic roles and sufficient contrast.
- A typographic system with distinct roles and readable line lengths.
- A layout suited to the content: editorial, utilitarian, data-dense, expressive, or another justified structure.
- Appropriate density, whitespace, borders, surfaces, and interaction patterns.
- Real imagery or product assets only where they add information or identity.

Do not automatically remove every gradient, rounded corner, card, shadow, or sans-serif font. Do not add a different visual gimmick merely to appear distinctive.

### 4. Implement with restraint

- Reuse the project's framework, dependencies, tokens, and components where appropriate.
- Prefer a small coherent set of reusable decisions over isolated page-specific decoration.
- Keep content truthful; never invent product capabilities, customer proof, statistics, or testimonials.
- Make primary actions obvious and ensure controls perform the behavior they promise.
- Implement responsive layouts deliberately, not as an afterthought.
- Respect keyboard navigation, visible focus, semantic HTML, contrast, and reduced-motion preferences.
- Avoid unnecessary dependencies, broad rewrites, and unrelated changes.

### 5. Verify the result

Review the page at representative desktop and mobile widths. Where tools are available, inspect the rendered page rather than relying only on source code.

Check:
- The page communicates what the product is and what matters without generic filler.
- Visual hierarchy makes the primary task clear.
- Typography, spacing, colors, and component styles are consistent.
- No decorative effect competes with content or harms readability.
- Responsive behavior, keyboard focus, contrast, and reduced motion are acceptable.
- Existing brand intent and functionality have not regressed.
- No placeholder content, fake data, dead controls, or accidental asset omissions remain.

If browser inspection or accessibility tooling is unavailable, state what was and was not verified. Do not claim visual or accessibility validation that did not occur.

## Completion report

Summarize:
1. The product context and visual direction chosen.
2. The generic patterns removed or retained, with reasons.
3. The concrete UI and component changes.
4. Responsive/accessibility checks performed and their limits.
5. Any remaining assumptions or follow-up work.

A successful result is not simply "less purple." It is a coherent, usable interface whose visual decisions make sense for this product.
