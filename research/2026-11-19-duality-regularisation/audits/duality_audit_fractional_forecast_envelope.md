# Independent audit of the forecast-envelope regularisation lemmas

Date: 19 November 2026 UTC.
Reviewer: independent worker `/root/adjoint_duality`.
CANDIDATE_VERSION:
- `notes/mollification_source_scaling_and_forecast_fibers.md`,
  Git blob `32eb567816b29fa152696fd529d5a309142ca8a0`.
- `notes/mollification_fractional_forecast_penalty.md`,
  Git blob `8656e692efbd152d4abcb2d2dcd347924ab1819a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate worker read both complete candidate versions, reconstructed their
contact/source calculation and exponent choices, and read the complete SCM32
source and matching audit. The original FCF32 source-field premises and
ZBU32 source/barrier sections were inspected. This is written mathematical
review, not formal verification or a fresh audit of the entire historical
law/communication dependency graph.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked: the deterministic projected-envelope construction, full-mark source
bound, fractional penalty inequality including p<1, legal spatial convolution,
scalar source comparison, source/contact exponent compatibility, and concave
capping under the stated original FCF source premise.
Not newly established: existence/uniqueness of every rough forecast martingale
problem, applicability of NDF/RWO after a selected stop, actual contact-source
exhaustion for every implementation, original two-color overlap, or the final
unrestricted Hölder estimate.

VERDICT: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**

## 1. Fragile contact step reconstructed

Set c(t)=T_*-t and choose an actual minimizing contact (a*,v*) for

    U(t,y)=inf [g(t,a-c(t)v,v)+|y-a|²/(2delta)+b|v-v0|^p].

Coercivity with p>0 keeps contact variables compact on compact (t,y) sets.
For a time differentiability point, holding this contact fixed in the two
time comparison inequalities yields

    partial_t U = partial_t g + v* dot grad_x g = Tg

because c'=-1. The original physical position is x*=a*-c v*.
At the output y+c w the competitor (a*+c w,v*+w) has exactly the same
original physical position x*. Hence the y penalty cancels at the two
receivers and the sender. Only the centered velocity penalty remains.

For 0<p<=2, concavity of r^(p/2) and the Euclidean parallelogram identity give

    (|z+w|^p+|z-w|^p)/2
       <= (|z|²+|w|²)^(p/2)
       <= |z|^p+|w|^p.

No derivative at z=0 is needed, and p<1 causes no missing chain rule.
Thus the excess between the output centered difference and the original
g centered difference is at most 2b|w|^p.

The second bound, at most 2, is also correct: use U<=1, nonnegative true
receiving values of g, and the nonnegative contact penalty
C*=U-g at the sender. The excess is at most 2-2C*<=2.
Therefore the combined bound is 2 min(b|w|^p,1). This tail cap is essential.

## 2. Sign, full tails, and source constant

The extremal generator is the minimum over even rows in [lambda,Lambda].
It is no larger than the original contact row applied to the output
difference. The pointwise contact comparison therefore has the correct
upper-source orientation for partial_t U + P^-_c U.

In polar variables, splitting at r=b^(-1/p) gives exactly

    integral min(b|w|^p,1)|w|^(-d-sigma) dw
       = |S^(d-1)| b^(sigma/p)
            [1/(p-sigma)+1/sigma].

The factor 1/2 in the generator cancels the factor 2 in the excess.
The displayed C_(d,sigma,p) Lambda b^(sigma/p) source is correct.
The two requirements p>sigma and p<=2 are used in different places:
the first makes the inner radial integral finite, the second proves
the uniform centered-difference majorant. Neither may be omitted.

The quadratic case p=2 is the same computation. Its two-certificate
feasibility thresholds reconstruct to sqrt(3) in dimension one and
(3+sqrt(57))/6 in dimension at least two in the stated relevant ranges.
Those are restrictions of the displayed quadratic certificates only.

## 3. Nonsmooth envelopes and the Jensen defect

The revised notes correctly use time differentiability and Alexandrov
twice differentiability in the output variable, not mere first
differentiability, for the unsmoothed pointwise integral.

The envelope is locally time-Lipschitz at each fixed classical stage.
It is semiconcave in y with upper Hessian delta^(-1)I and is bounded.
Its gradient is locally BV; the Hessian-measure formula gives

    integral_K |delta_e² U| dy <= C_K |e|²

on buffered compact sets for small e. Integrating this against the
stable measure is finite for sigma<2; boundedness handles large marks.
Thus the a.e. source inequality can legitimately be spatially convolved
even if a downward cusp has pointwise generator -infinity at an exceptional
point.

The square-root estimate uses only nonnegativity of the contact value
g+b|v-v0|^p and the quadratic output penalty; fractional p does not alter
it. It gives the same three SCM32 Jensen majorants with
A_Q=c(t)^2/(2delta).

The extremal is concave in each centered difference, so mollification
creates a POSITIVE Jensen defect. The candidates retain this defect,
with the correct factor r_ext/2, instead of reversing Jensen.
The SCM32 full-tail estimate applies without importing a derivative of
the original coefficient.

Spatial smoothing and local time Lipschitz continuity provide a version
of the time derivative that is continuous in y for almost every common
physical time. The convolved source inequality therefore holds at all
valid y for those times. A null set of physical times has zero dt
occupation for any actual law. No phase density is used in that passage.

## 4. Selector and actual-law restrictions

The smooth-sign selector has values in [lambda,Lambda], is even in w,
and depends only on (t,y,w). Its defect from the minimizing sign is bounded
by (r_ext epsilon/2) times the full integral of min(|w|^kappa,1), which
is finite for sigma<kappa<2. At c=0 the output differences vanish.

For Y=X+c(t)V, exact transport cancels and the physical jump is c(t)w.
Consequently the written stopped Dynkin identity is correct whenever
the candidate's actual selected-row law and source-valid stop have been
constructed. The argument does not create that law by algebra alone.

Every expectation in the source/contact estimates is to be read at the
stopped output (T wedge tau,Y_(T wedge tau)) when only a stopped source
inequality is available; alternatively the global valid-source setting
permits tau=infinity. Extending a source estimate beyond its honest stop
would not be justified by the calculation. The candidate explicitly
retains this scope in its law section.

Likewise, fixed smoothing/sign parameters select a new actual row. One
cannot use a source certificate on that new law as an estimate on an
earlier SHF/RWO history, and a flag-dependent continuation does not become
a conservative forecast-only Markov family. These cautions are retained.

## 5. All-order source/contact certificate and retained source

With s=0 and separately vanishing smoothing, sign, and birth errors,

    EU <= C T b^(sigma/p),
    E|v*-v0|^p <= C T b^(sigma/p-1).

The second estimate is a moment of a selected CONTACT velocity. It is
not a moment of the original process velocity. For finite smoothing,
U<=2U_eta+2eta² supplies the additional error divided by b, as the
candidate states.

Putting b=T^r, simultaneous source o(T^P) and contact o(1) require

    p(P-1)/sigma < r < p/(p-sigma).

This interval is nonempty exactly for P<p/(p-sigma). For any fixed
sigma<2 and finite P>1, choosing p=sigma+epsilon_p with

    0<epsilon_p<min(2-sigma,sigma/(P-1))

does satisfy the condition. The constant 1/(p-sigma) may be large but
is fixed before T tends to zero. Thus the fractional penalty removes
the displayed quadratic feasibility obstruction at every order.

It does not dispose of a nonzero original source. The complete contact
bound contains sT/b, and the source bound contains sT. Under the proposed
native cap, s=A0/H after the inner classical limit. At fixed H this
contributes order T, which fails the required o(T^P) comparison for P>1.
No choice of p or smoothing scale removes it.

## 6. Concave cap and original fields

A smooth concave nondecreasing cap equal to u below 1/2 and to 1 above
3/2, with derivative in [0,1], exists (integrate a smooth symmetric
decreasing transition derivative). Its jump chain remainder is
nonpositive. Applied to F/(alpha H), the source upper bound is therefore

    b_* g <= a_j/(alpha H).

The true receiving values are retained in the remainder, and the source
is evaluated under the original row. Because the cap is strictly above
1/2 above the linear region, g<=h<1/2 implies F<=alpha Hh.
The cap preserves the claimed low-contact raw scale.

The candidate's final native separation paragraph is correctly presented
as a pointer to the saved gap lemma with its exact barrier terms; it is
not a new proved comparison for arbitrary contact pairs. This audit does
not promote that paragraph to an unconditioned separation theorem.

## 7. Remaining obligations

The new reliable conclusion is an all-order penalty/source tradeoff for
a forecast-only envelope, with a uniform pointwise mollification source
on its own legitimate law. To reach the unrestricted target, one still
needs:

1. Original normalized barrier-source payment at the required communication
   scale, or a different source construction that genuinely removes it.
2. Quantitative comparison of original physical receivers with the selected
   contacts, including actual process velocity and position errors.
3. Source-valid contacts and honest exits through the chosen native limits.
4. The communication/source estimate on the same actual histories, with the
   original fixed-T, inner-classical, then outer-sharp order.

None is supplied by the source/contact exponent algebra alone.

