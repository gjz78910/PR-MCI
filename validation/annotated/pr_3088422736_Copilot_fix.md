# PR Annotation: 3088422736

## 📊 PR Metadata

- **PR ID:** 3088422736
- **PR Number:** #6682
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/elsa-workflows/elsa-core/pull/6682

## 📈 Code Change Statistics

- **Files Changed:** 0
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** N/A

---

## 📝 PR Title

```
[WIP] Workflow does not continue to next Flowchart step after a "ScheduleActivity" Alteration has been executed, starting with v3.3.1
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ## Description
> Given a **Flowchart** workflow with multiple steps, each of which is a Sequence of activities, if the workflow faults on a bookmarking step, and then we run a **ScheduleActivity alteration** (after fixing the underlying exception case), then the alteration runs successfully, but when resuming from the bookmark, Elsa will run the rest of the steps in the current sequence, but it will NOT continue to the next Flowchart step.
> 
> This works fine in Elsa v3.3.0, but the issue presents itself starting with v3.3.1.
> 
> This applies to the **ContinueWithIncidentStrategy** which is required, as far as I can tell, to resume a faulted workflow...something very important for our enterprise customers.
> 
> One interesting behavior I see is that when the fault occurs in v3.3.1+, not only is the faulting activity's status set to "Faulted", but all ancestor activities in the workflow are also set to a "Faulted" status. This does not occur in v3.3.0...only the activity that faulted is set to "Faulted" and the ancestor activities remain in "Running".
> 
> ## Steps to Reproduce
> I've created a github repo to reproduce this issue with simplified activities.
> 
> [https://github.com/cali-llama/elsa-bug-demo](https://github.com/cali-llama/elsa-bug-demo)
> 
> On the main branch, which is currently targeting **Elsa v3.3.1** nugets, you can see the problem is you run the project's web api and then...
> 
> 1. start a workflow by hitting the `http://localhost:5151/workflow/start` endpoint, which will cause the workflow to start and then exception, and then subsequently run the alteration.
> 2. resume the workflow by hitting the `http://localhost:5151/workflow/resume` endpoint.
> 
> Given the following workflow...
> ```
> public class FaultingBookmarkWorkflow : WorkflowBase
> {
>     protected override void Build(IWorkflowBuilder builder)
>     {
>         builder.WorkflowOptions.IncidentStrategyType = typeof(ContinueWithIncidentsStrategy);
>         var flowStepOne = new Sequence
>         {
>             Activities =
>             {
>                 new WriteLine("Step 1, Pre Event"),
>                 new FaultingEvent("Resume"){ Id = Constants.FaultingEventActivityId },
>                 new WriteLine("Step 1, Post Event")
>             }
>         };
> 
>         var flowStepTwo = new Sequence
>         {
>             Activities =
>             {
>                 new WriteLine("Step 2, First Activity")
>             }
>         };
>         
>         builder.Root = new Flowchart
>         {
>             Activities = { flowStepOne, flowStepTwo },
>             Connections = { new Connection(flowStepOne, flowStepTwo) }
>         };
>     }
> }
> ```
> 
> When you do this you will see that the final `WriteLine` activity with "Step2, First Activity" does not get executed when resuming the workflow. If you change the Elsa nuget targets to v3.3.0, this works as expected.
> 
> ## Environment
> I'm running .NET9 via Mono on a MacOS Apple M2 Max ARM chip


Fixes #6458.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.

<!-- Reviewable:start -->
- - -
This change is [<img src="https://reviewable.io/review_button.svg" height="34" align="absmiddle" alt="Reviewable"/>](https://reviewable.io/reviews/elsa-workflows/elsa-core/6682)
<!-- Reviewable:end -->

```

---

## 📁 Files Changed

(File list not available)

---

## 🔧 Code Patches (Full Diffs)

Task: fix. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description claims to fix a workflow bug but contains zero code changes, indicating no actual implementation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** WIP PR with detailed bug description but no files modified, suggesting work hasn't been committed yet.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** PR describes a specific bug fix with detailed reproduction steps but has zero files changed and zero lines modified, indicating the fix hasn't been implemented despite the description.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [x] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

PR description provides detailed bug report and claims to fix issue #6458, but statistics show 0 files changed and 0 lines added/removed, indicating no code modifications were made.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
