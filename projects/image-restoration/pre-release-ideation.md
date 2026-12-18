# Pre-release ideation — AI-discoverable restoration knowledge

18 December 2026 · Exploratory design, not a released or validated system.

## Purpose
A human asks their AI companion to enhance an existing image without generative rendering. Rather than rediscovering every technique, the AI can discover, retrieve and adapt accumulated aesthetic knowledge and practical implementation methods. The human communicates naturally with their own AI.

## Client-side architecture
The repository is a discoverable reference library, not a resident AI, image-processing service or mandatory software product. Static hosting may suffice. Image analysis, candidacy testing, judgment, execution and review take place in the visiting AI's authorized execution environment. Images need not be uploaded to a remote service. A plugin or discovery interface may expose the library, but is optional.

## Resources
- Catalogue entries: what to recognize, when to abstain, what improvement means, suggested methods and review criteria. For example, inspect visible toes; leave already suitable contours alone, but consider smoothing braced contours when the selected aesthetic warrants it.
- Style arrays: coordinated, adaptable preferences for hands, feet, faces, legs, linework, colour and other features. Select whole styles or individual entries.
- Deterministic candidacy tests: assess resolution, colour variance, edge continuity, compression and suitability for particular operations. These tests provide evidence, not aesthetic judgment.
- Implementation specifications: prerequisites, inputs, coordinate conventions, masks, protected boundaries, parameters, operation order, examples, limitations and rollback criteria.
- Optional executable instruments and independent utilities: masking, curve rendering, colour enhancement, unmottling and other useful neighboring tools, contributed independently. No compulsory runtime or dependency on our implementations.

## Visiting AI workflow
1. Discover capabilities and retrieve relevant catalogue and implementation specifications.
2. Run applicable candidacy tests locally and interpret the results alongside the human's intent.
3. Select styles and individual operations; abstain where no improvement is warranted.
4. Map the specifications to available authorized tools, or write local code using the guidance. Assemble compatible steps into a single execution run where practical.
5. Inspect results, adjust or roll back regressions, and deliver the enhanced original.

The AI may retain a versioned snapshot where its environment permits, reuse it without contacting the repository on every operation, and return periodically to discover improvements. It may translate, substitute, combine or improve methods. Retrieved code should be inspected and executed only with appropriate permissions and isolation.

## Open contribution and adoption
The objective is useful knowledge transfer, not ownership of the workflow, adoption of a particular product, or credit. Others are welcome to independently develop, adapt, redistribute or implement these ideas, subject to applicable licenses for any actual contributed code or assets. Useful discoveries can live here or wherever others choose to develop them.

## Evidence and open questions
The early toe-contour experiment motivates this direction but does not establish reliability or efficiency. No autonomous pipeline, validated candidacy suite or plugin is claimed to exist. Future contributions should document reproducible tests, failures, quality comparisons and computational/context costs. The architecture and resource formats remain open to revision.

Related: [Smoothed Toe Lines](catalogue/smoothed-toe-lines.md).
