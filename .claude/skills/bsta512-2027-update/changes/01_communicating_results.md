# Change 01: Communicating results at three levels

## Goal

Every time the course interprets a result, students should see (and later
write) **three versions** of the same result, each for a different audience:

| Level | Audience | Purpose |
|------|----------|---------|
| **1. Statistical** | Statisticians, a methods section, a grader | Precise and complete. This is the "correct" interpretation the course already teaches. |
| **2. Public health / clinical colleague** | An epidemiologist, clinician, or PH practitioner | Accurate but readable; focuses on size, direction, and practical meaning. Field vocabulary (association, adjusted, CI) is fine. |
| **3. Lay person** | A community member, patient, reporter | No jargon. Conveys direction, rough size in everyday units, and honest uncertainty in words. |

Level 1 is the existing "General statement" / "In our example" content. Levels 2
and 3 are new.

## Rules for each level

### Level 1: Statistical
Keep the course's current wording (see `lessons/04_SLR_Inf_Pred/04_SLR_Inf_Pred.qmd`,
"Interpreting the coefficient estimate…"). Must include:
- the unit change in X and the units of Y
- "expected" / "average" / "mean" (the estimate is about the mean of Y, not individuals)
- the estimate **and** the 95% CI (and p-value / test decision when a test was done)
- in MLR: "adjusting for / holding constant <the other covariates by name>"
- the population it describes (e.g., "countries in 2011")

### Level 2: Public health / clinical colleague
- Lead with the finding, not the method: direction + size + CI.
- Rescale X to a **meaningful unit** when 1 unit is tiny or odd (e.g., per 10
  cell phones per 100 people, per 5 kg/m² of BMI). Compute rescaled numbers with
  inline R (`10 * b1`, and the CI endpoints times 10), never by hand.
- Say "is associated with", not "causes" / "leads to" / "increases" (unless the
  design is randomized; flag it if unsure).
- Name the adjustment set briefly ("after adjusting for age and sex").
- Add one clause on practical/clinical relevance when the lesson supports it,
  or a `<!-- NICKY: is this clinically meaningful? -->` note when it doesn't.
- "Statistically significant" is allowed but must come with the size of the effect.

### Level 3: Lay person
- No: coefficient, slope, estimate, β, CI, p-value, significant, regression,
  model, covariate, adjusted, variance. (A "model" may be "our analysis".)
- Use everyday units and round sensibly (usually whole numbers or 1 decimal).
- Express uncertainty in words: "our best guess is about X, but it could
  reasonably be anywhere from A to B".
- Keep the **average vs individual** distinction: "on average, countries with…",
  never "a country with more phones will live longer".
- Keep it non-causal: "countries with more cell phones **tend to** have…".
- Name who it applies to ("among countries we looked at").
- 1-3 sentences. Ask: could a relative with no stats background repeat it back?

## How each kind of result translates

Use these patterns. `X`, `Y`, units, and numbers come from the lesson.

| Result type | Level 1 core | Level 2 core | Level 3 core |
|---|---|---|---|
| Slope (SLR) | For every 1-unit increase in X, expected Y changes by b̂₁ units (95% CI: LB, UB). | Each [k-unit] higher X is associated with a [k·b̂₁]-unit higher average Y (95% CI: …). | Places/people with more X tend to have higher Y: about [k·b̂₁] more for every [k] more X, maybe as little as … or as much as …. |
| Intercept | Expected Y when X = 0 is b̂₀ (95% CI …). Note whether X = 0 is meaningful. | Report only if X = 0 is meaningful; otherwise say it isn't interpreted. | Usually omit; if X = 0 is meaningful, plain-language version. |
| Hypothesis test of slope | Reject / fail to reject H₀: β₁ = 0 at α = 0.05 (t = …, p = …). | There is (or isn't) evidence of an association between X and Y (p = …), with size + CI. | "We found clear evidence…" / "We didn't find clear evidence… which doesn't prove there's no link." |
| CI for mean response | We are 95% confident the average Y for X = x₀ is between LB and UB. | Average Y among [group with X = x₀] is estimated at ŷ (95% CI …). | On average, [group] has a Y of about ŷ; our best range is LB to UB. |
| Prediction interval | We are 95% confident a new observation with X = x₀ has Y between LB and UB. | An individual [unit] with X = x₀ would be expected to have Y between LB and UB (95% PI). | A single [person/country] like this could have a Y anywhere from about LB to UB; individuals vary a lot more than averages. |
| Categorical covariate (vs reference) | Expected Y for group B is b̂ units higher than reference group A (95% CI …). | Group B has, on average, b̂ higher Y than group A (95% CI …). | On average, people in group B have about b̂ more Y than people in group A. |
| R² | b% of the variation in Y is explained by the model with X. | X accounts for about b% of the variability in Y in this sample. | X explains some but not most of the differences in Y; many other things matter too. (Match words to the size.) |
| MLR coefficient | …holding <covariates> constant. | …after adjusting for <covariates>. | …when comparing [units] that are similar in <covariates in plain words>. |
| F-test / nested models | Reject / fail to reject H₀ that the added coefficients are all 0 (F = …, df, p = …). | Adding <variables> meaningfully (or doesn't meaningfully) improve how well we can explain Y (p = …). | Knowing <variables> does / doesn't help us better understand Y beyond what we already knew. |
| Interaction | The association between X and Y differs by Z: slope in Z=a is …, in Z=b is …. | The association between X and Y is stronger/weaker for group … (difference in slopes …, 95% CI …). | The link between X and Y isn't the same for everyone: it's stronger for … than for …. |
| Transformed (log) Y or X | Multiplicative / percent change, back-transformed, with CI. | Percent change per unit (or per doubling) of X, with CI. | "about N% higher" in plain words. Never say "log". |

## Where to apply it

### Lessons (slides)
- **Full introduction in Lesson 04 (`04_SLR_Inf_Pred`)**, where the first
  complete result (estimate + CI + test) appears. Replace or extend the slide
  "Usually three options for your interpretations". Keep the three wording options
  under Level 1 and add a new slide right after: "Communicating results to
  different audiences", with the level table above (short) and the worked example
  below.
  <!-- NICKY: should Lesson 03 get a one-slide preview (point estimate only, no CI)? -->
- **Each later lesson that introduces a new kind of result** (see the
  table rows: CI for mean / PI in 04, categorical in 05, R² in 06,
  transformations in 07b, MLR in 09, F-test in 10, interactions in 11/12):
  add **one** three-level box for the first key example of that new result type.
  Don't triple every interpretation in the deck: other interpretations stay
  Level 1 only.
- **16_Poster_help**: add a short reminder that the poster's results/conclusion
  should be written at Level 2, with a Level 3 sentence for the "take-home
  message".
- **key_info files**: add the three-level version for the lesson's main result
  only.

### Formatting on slides
Default: a `panel-tabset` with three tabs inside the slide, so it fits on one
slide and the instructor can click through:

```markdown
## Communicating the slope to different audiences

::: panel-tabset
### Statistical
For every additional cell phone per 100 people, the **expected** life expectancy
increases `r round(b1, 3)` years (95% CI: `r round(b1_lb, 3)`, `r round(b1_ub, 3)`).

### PH / clinical colleague
Among countries in 2011, every 10 additional cell phones per 100 people was
associated with a `r round(10*b1, 2)`-year higher average life expectancy
(95% CI: `r round(10*b1_lb, 2)`, `r round(10*b1_ub, 2)`).

### Lay person
Countries where more people have cell phones tend to have longer life
expectancy: about `r round(10*b1, 1)` more years, on average, for every 10 more
phones per 100 people. The true difference could reasonably be anywhere from
about `r round(10*b1_lb, 1)` to `r round(10*b1_ub, 1)` years. This doesn't mean
phones make people live longer; wealthier countries likely have both.
:::
```

If the slide already uses inline R like `tidy(model1, conf.int = T)$conf.low[2]`,
reuse that pattern (or define `b1`, `b1_lb`, `b1_ub` once in a hidden chunk
just before the slide, with `#| echo: false`).

For non-slide documents (homework, answer keys, labs), use three bolded labels
(**Statistical:**, **PH/clinical colleague:**, **Lay person:**) instead of tabs.

### Homework
- In each homework, pick **1-2** existing interpretation questions (prefer the
  main result of the assignment) and add a part: "Now write this result for
  (a) a public health or clinical colleague and (b) a lay person." Add the
  level descriptions as a short note the first time (HW 2, or the first HW
  after Lesson 04); later HWs just ask for the three versions.
- Don't add it to every interpretation question.
- **Answer key** (`hw_answers/`): give a model answer for all three levels,
  plus a one-line "what graders look for" note for Levels 2 and 3 (e.g.,
  "non-causal language; meaningful unit; uncertainty stated").

### Project labs
- In lab instructions where students interpret their model (Labs 3-4 and the
  poster), require all three levels for the main association of interest.
- In the matching rubric, add a criterion: "Communicates the main result
  accurately at the statistical, PH/clinical, and lay-person levels". Points
  aren't set here: add `<!-- NICKY: points? -->`.

## Checklist before finishing a file
- [ ] All three levels state the **same** result (same direction, consistent numbers)
- [ ] Level 1 still has "expected/average", units, CI (and adjustment in MLR)
- [ ] Level 2 uses a meaningful unit and "associated with"
- [ ] Level 3 has no banned jargon, has uncertainty in words, isn't causal, keeps "on average"
- [ ] All numbers are inline R
- [ ] The slide still fits (tabset, not three stacked boxes)
