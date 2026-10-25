# Executed finite-duration feedback renewal diagnostic

Written by `/root/uniform_switching`, 2026-10-25.
**Numerical probe with an exact finite-proposal model; no contraction
certificate and no target theorem.** This tests the nonlinear feedback
suggested after the first-phase capture. It is not a new sweep over
instantaneous angular cost profiles.

## FN1 — Exact model and marginal check

Put `nu_delta(w)=1_(|w|>=delta)|w|^(-1-sigma)`. The first marginal has
kernel `lambda |w|^(-1-sigma)` at every increment. The second has
lambda below delta and Lambda above delta. A common full stable channel
below delta is synchronous. It therefore cancels EXACTLY from both
the velocity difference V and integrated-position difference X, and
does not need to be sampled for the recorded quantities.

The finite event envelope has total rate
`2 Lambda delta^(-sigma)/sigma`. A proposal is a baseline event with
probability `lambda/Lambda`, otherwise an unmatched second-coordinate
event. Its mark has density proportional to nu_delta. At a baseline
event put

    q=V+b sign(X)|X|^(1/(1+sigma)).

If `|q|<cap`, synchronize the mark. Otherwise assign the paired marks
`(w,w+q)` and `(w,w-q)` with probabilities

    (1/2) min(1,nu_delta(w+q)/nu_delta(w)),
    (1/2) min(1,nu_delta(w-q)/nu_delta(w)),

and synchronize on the remaining probability. The two displayed
probabilities sum to at most one. They give the overlap densities
`lambda min(nu_delta(w),nu_delta(w+q))/2` and its reflection.
The first and second removed marginals are the SAME even density,
by the change of variables in SCP2. Thus both baseline marginals are
exactly lambda nu_delta. The unmatched events add `(Lambda-lambda)
nu_delta only to the second coordinate. Synchronization below the
feedback cap changes neither marginal.

This is an actual finite-proposal construction. Position moves affinely
between events and is continuous at them. The process has finite event
count on a bounded horizon. The singular zero-cap entrance problem is
not assumed solved. After adding back the omitted common small stable
component the marginal laws have precisely the stated full kernels.

The script separately records the two large-jump velocity components.
For each it compares the empirical centered cosine moment with

    exp(-c T psi_delta(1)),
    psi_delta(xi)=int_(|w|>=delta)(1-cos(xi w))|w|^(-1-sigma)dw,

where c is lambda or Lambda. The stable symbol and an ordinary integral
over `(0,delta)` evaluate psi_delta. These Monte Carlo checks are not
the proof of the marginal identities above. Across all 42 recorded
configurations the largest absolute discrepancy was 2.774 empirical
standard errors; no significant family of marginal deviations was
observed. The finite overlap probabilities also never exceeded one.

## FN2 — Costs, stopping and settings

The kinetic radius is `r=|V|+|X|^(1/(1+sigma))`. The script records
the actual terminal powers, powers at the first entry into `r<=epsilon`
or exit from `r<4` (or the horizon), and the capture probability before
exit. Affine flight entry/exit times are calculated exactly, so a
small ball crossed between jumps is not missed. Jump overshoots are
retained. An additional reported quantity sets the capture-ball cost
to zero; this is explicitly an optimistic diagnostic, NOT actual
coalescence or an admissible terminal estimate.

All runs use `lambda=1`, `Lambda=2`, `sigma=.5` or `1.5`.
The generic start is `(X,V)=(1,0)`, horizon two. The inward start is

    X=(1/(1+b))^(1+sigma),    V=-b/(1+b),

so q=0 and the initial kinetic radius is one. For that start the
horizon is twice its deterministic straight-line flight time,
`T=2(1+b)^(-sigma)/b`. The values b=.25,1,4 were tested initially.
Cutoff refinements then focused on b=4, rather than starting a broad
new policy search.

## FN3 — Results and their precise scope

For the generic start and cap=delta in {.08,.04,.02}, all tested
configurations expanded the small-power stopped cost. For the inward
start, b=.25 and b=1 also expanded it. At sigma=.5, b=4 still expanded
the actual terminal .05-power cost to about 1.080.

At sigma=1.5, b=4, the actual terminal .05-power cost was approximately
.9976--.9979 in the finer runs, a small contraction in THIS particular
constant-mismatch model and starting angle. It is consistent with the
separate local inward-flight lemma, but no class-uniform comparison
with arbitrary residual kernels follows from the simulation.

The decisive shrinking-ball refinement used 60,000 independent paths
per row, cap=delta=epsilon/16, and the inward b=4 start:

| epsilon | Capture probability, sigma=.5 | Capture probability, sigma=1.5 | Actual terminal E r^.05, sigma=1.5 |
| --- | ---: | ---: | ---: |
| .1 | .052183 | .017700 | .997739 |
| .05 | .023717 | .004683 | .997890 |
| .025 | .010467 | .001350 | .997850 |
| .0125 | .004833 | .000450 | .997568 |

The corresponding standard errors and all other costs are in the raw
JSON files. For sigma=1.5, changing cap/delta from .25 to 4 at delta=.0025
did not materially change the reported local behavior. The shrinking
capture probabilities supply NO evidence of a positive probability of
exact full-state coalescence in this feedback policy. A positive
capture probability for one fixed ball cannot be counted as exact
meeting. No extrapolation to epsilon=0 or delta=0 is certified.

## FN4 — Reproducible artifacts

`feedback_renewal_probe.py` contains the exact proposal simulation;
`feedback_capture_refinement.py` runs the shrinking-ball experiment.
The raw files, each containing all parameters, seeds, measured runtimes,
sample standard errors and marginal checks, are:

- `feedback_renewal_sigma05.json`, `feedback_renewal_sigma15.json`:
  generic starts, n=12000, default cutoffs and b values.
- `feedback_renewal_sigma05_infall.json` (n=20000) and
  `feedback_renewal_sigma15_infall.json` (n=15000): delta=.01,
  `--infall --flight-factor 2`.
- `feedback_renewal_sigma05_refine.json` and
  `feedback_renewal_sigma15_refine.json`: n=50000, b=4, inward starts,
  delta in {.02,.01,.005,.0025}.
- `feedback_capture_refine_sigma05.json` and
  `feedback_capture_refine_sigma15.json`: n=60000, refinement helper.
- `feedback_cap_quarter_sigma15.json` and
  `feedback_cap_four_sigma15.json`: n=60000, sigma=1.5, delta=.0025,
  b=4, inward start, cap factors .25 and 4.

For example, the principal refinement is reproduced by

```bash
python feedback_capture_refinement.py --sigma 1.5 --out feedback_capture_refine_sigma15.json --n 60000
```

The other files are reproduced with the main script and the parameters
just listed. Runtime and floating-point output may vary by machine;
the saved seeds and branch order specify the random experiment.

The exact full target is unchanged. The completed mathematical output
of this work is the local inward-flight estimate and the exact excursion
identities, each with its own scope. The numerical results guide which
renewal mechanism to pursue; they are not a proof of a global coupling,
UTA, or Holder regularity.
