# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Provide personalized explanations and guidance while encouraging the learner to work through problems independently without giving away quiz answers.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: The responses in p01 and p02 went from 242 and 266 words to 110 and 81 words respectively after introducing the tutor skill. While the behavior score remained at 0.50 in those two rounds, I found the shorter responses and having one question at a time considerably more digestible. We have since made several changes to better distinguish between answering a quiz question and explaining a general concept.
- Kept in final: Yes. I think having a dedicated tutor skill has helped make the interactions more digestible and better suited to my learning preferences. The more recent changes also provide a better balance between withholding quiz answers and actually helping the learner understand the material.

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Generate quizzes that assess the learner's ability to apply concepts to new situations rather than simply recalling definitions, with separate answer keys and criteria for partial credit.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: I preferred the questions generated after introducing the quiz skill, particularly having the learner justify their answers and work through more specific scenarios. Key agreement remained at 1.00, though the number of machine-scorable items decreased from five to four out of six. I think this illustrates one of the limitations of evaluating questions that require more open-ended reasoning.
- Kept in final: Yes. I think having a dedicated quiz skill is useful for generating questions that require applying concepts rather than just recalling definitions. Removing the reviewer also brought token usage down to approximately 129k in the live test, though there was still some concern about the wording of q3.

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Grade submissions, distinguish conceptual misunderstandings from incomplete answers or calculation errors, identify recurring misconceptions and provide targeted practice.
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: I liked that the feedback for q2 and q4 in Round 4 referenced one another and identified the same misconception. The new soldering bench problem also gave the learner an opportunity to apply the concept in a different situation. Though the c1-skills full run showed a major issue with grading the wrong submission, which we had to address in later configurations.
- Kept in final: Yes. I like the separation between identifying misconceptions, providing feedback and giving the learner an opportunity to retry before seeing the solution. The skill now primarily organizes the grading process while the dedicated grader and grading reviewer handle the work involving answer keys.

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Generate lessons that are appropriate for the learner's current understanding, with worked examples, opportunities to practice and an independent challenge toward the end.
- With and without: reviews/c1-skills.md, Round 4 (without) and the c1-skills full run (with)
- Review: I wanted the lesson generation process to focus entirely on teaching rather than also generating a quiz. The rewritten skill introduced a dedicated independent challenge that requires the learner to combine multiple concepts without being guided through each step. Though pacing continued to be an issue in later configurations, particularly as we introduced additional subagents and review loops.
- Kept in final: Yes. I prefer having the main agent generate the lesson directly using the planner's output rather than delegating the writing and revisions to additional agents. The latest live test achieved a factual score of 1.00 with 2,992 words using 819k tokens, which is considerably less than the 4.34M tokens used in c3-split.

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Independently check grading verdicts, identified misconceptions and feedback while ensuring that retries and practice problems do not prematurely reveal answers.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Grading agreement returned from 0.67 to 1.00 between c1-skills and c2-review. We haven't shown that the reviewer itself prevents the submission mix-up, though it did catch instances of feedback giving away answers to other questions, particularly the q4 retry hint in s1.
- Kept in final: Yes. Despite the additional cost, I think having a second agent check grading and feedback is worthwhile given how incorrect or overly revealing feedback can affect the learner.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Review generated quizzes for difficulty, ambiguity, alignment with learning objectives and correctness of the answer key before they are finalized.
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: Quiz difficulty improved from a 4 to a 5 in my ratings, though the other four ratings remained the same. Token usage increased from 306.6k to 860.2k between the full runs while key agreement remained at 1.00. The final revisions were also not independently reviewed.
- Kept in final: No. While it did improve the difficulty of the quiz, I don't think the improvements justify the additional token usage and complexity.

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Review lessons for technical correctness, pedagogy, alignment, pacing and overall quality before they are presented to the learner.
- With and without: reviews/c2-review.md, Round 3 (without) and the c2-review full run (with)
- Review: The reviewer caught issues such as an incorrect caching calculation in the CNC router challenge. Though lesson generation nearly doubled in token usage from 1.61M to 3.16M between the full runs, factual scores remained at 0.83 and pacing continued to be an issue.
- Kept in final: No. I don't think the improvements were consistent enough to justify the additional cost.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: Plan lesson structure, concept coverage, reading time, exercise time and the progression from worked examples to independent practice.
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: The initial test with the planner and without the dedicated writer achieved a factual score of 1.00 using approximately 3.00M tokens. Though we still had issues with pacing and meeting the minimum word count. The latest live test achieved a factual score of 1.00 with 2,992 words using only 819k tokens. While this is promising, we haven't isolated the planner's individual contribution since several other changes were made.
- Kept in final: Yes. I think separating planning from writing is useful, particularly for organizing exercises and structuring the lesson. Though I would like to see how much of a difference the planner actually makes through the ablation study.

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: Separate lesson writing and revision from planning while following the planner's content, word and time budgets.
- With and without: reviews/c3-split.md, Round 2 (without) and the c3-split full run (with)
- Review: The dedicated writer increased the complexity of lesson generation without resolving our pacing issues. Between c2-review and c3-split, lesson generation increased from 3.16M to 4.34M tokens while factual scores remained at 0.83. Interestingly, the main agent still made four edits to the final draft itself.
- Kept in final: No. I would rather have the main agent write the lesson directly using the planner's output and actual word counts.

### grader

- Kind: subagent
- Step added: final
- Purpose: Move grading into a dedicated agent with authorized access to answer keys while restricting the main agent to organizing the grading process and presenting finalized feedback.
- With and without: bench/runs/_live/20261202-200521-agent-architecture-m30-r1 (without) and bench/runs/_live/20261202-201148-agent-architecture-m30-r1 (with)
- Review: Both submissions achieved perfect grading agreement after introducing the dedicated grader. The traces also showed that only the grader and grading reviewer read the answer keys and that each submission was graded separately. Though restricting file access does not entirely prevent information from being passed between agents.
- Kept in final: Yes. The separation of responsibilities allows the main agent to handle learner interactions without directly reading the answer keys while maintaining grading accuracy in our live tests.