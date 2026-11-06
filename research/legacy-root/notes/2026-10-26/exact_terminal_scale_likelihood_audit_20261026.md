# Separate full audit of exact-terminal-scale steering

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.
Candidate: `exact_terminal_scale_likelihood_20261026.md`, frozen
`cbe2ab10e3ab1d79317179ec960f8fec27ad59aa`.
Verdict: **NO_GAP_FOUND** for ETS1--6 in the stated actual-law setting.

I read the full candidate and complete OCG, RCS, RLM, and ONC sources
at the versions named in it. The OCG/RCS reading was also used in my
separate ONC audit. I reconstructed the modified schedule, its geometry,
the noise summation, and the likelihood exponent below. SCI's underlying
classical-test and process-construction interface remains an imported
dependency, not a newly verified general martingale-problem theorem.
The author and the OCG geometry author had described the mechanism
before this review; this is a separate-sampler written audit with that
shared motivation disclosed.

## Exact endpoint and one common gate

For `L/A>1`, the ceiling defining n gives `q_l<=q_max`. As L tends to
infinity, `log(L/A)/ceil(log(L/A)/log(q_max))` tends to `log(q_max)`.
Thus decreasing a structural l_0 makes n positive and
`q_min<=q_l<=q_max` for all admitted widths. The identity
`A q_l^n=L` gives `r_n=l/4` exactly.

Since `q_l>=q_min` and `r_0<1`, one has `r_k<=rho_k`. Hence the padded
initial wait is nonnegative. Its upper bound follows by retaining the
common k=0 term:

    t_0 <= 32 sum_(k>=1) rho_k
         <= 32 r_0^(1+beta_min)/(1-r_0^beta_min)
         <= (32/1023) r_0 < r_0/24.

The finite stages therefore end at the SAME G_0 for every width.
The independent uniform shift adds at most r_0/16, giving total initial
waiting time at most 5r_0/48. OCG's relative speed bound below 2 then
gives the RCS initialization bound `r_0/2+2(5r_0/48)=17r_0/24<r_0`.
The fixed gate, observation interval, and physical endpoint all fit
inside T_star=65r_0, exactly as asserted.

## Uniform geometry and retained original noise

The identity
`e_k=c_mark r_k^beta_l=c_mark r_(k+1)/r_k` is the only scale relation
used in OCG's transport contraction. Its receiving-center clipping
checks, reset window bounds, and no-simultaneous-tag argument therefore
remain unchanged. The stage endpoint error is
`160 r_k e_k=(5/16)r_(k+1)`.

The chosen beta interval is fixed before l varies. With
`a_*=1-beta_max sigma>0`, each stage's original-noise failure is bounded
by a structural constant times `r_k^a_*`. Moreover

    sum_(k<n) r_k^a_* <= sum_(k>=0) rho_k^a_*
      <= r_0^a_*/(1-r_0^(a_* beta_min)).

This tends to zero with r_0 and supplies the claimed uniform 1/16
allowance. The global original-noise allowance can simultaneously be
made at most 1/16. The no-tag probabilities sum to at most 1/16.
Their union bound gives success at least 13/16, uniformly in l and
the independent shift; it does not require these three kinds of events
to be independent. All original small jumps are retained.

Receiving radii stay within OCG's bounds because
`r_0^beta_min<=1/1024`. Consequently its global velocity bounds and
the strict position/velocity margins used in ONC remain valid. The
new construction contains only the preliminary stages and has no final
observation tag whose likelihood cost would change the exponent.

## Likelihood sum and the exponent

OCG's bounded source/receiving ranges imply, uniformly in beta_l,

    M_k <= C(k+5) r_k^(-1-beta_l d).

The stages are deterministic, sequential, and have at most one tag
each. RLM4's conditional one-stage estimate therefore applies to every
stage, including any active stage ending without a tag. An original-only
waiting interval contributes likelihood one. This gives
`E_P R_l^2<=product_(k<n)(1+M_k)`.

The exact geometric sum, now with no terminal overshoot, is

    sum_(k<n) log(1/r_k)
       = A (q_l^n-1)/(q_l-1) = (L-A)/beta_l.

Thus the leading coefficient is `d+1/beta_l`. The remaining stage
constants and log(k+5) terms have total `O(n log(n+5))`, uniformly in
l; this is o(L) because n=O(log L). Since beta_l tends to beta_max,
every strict exponent `p>d+1/beta_max` gives a uniform bound
`E_P R_l^2<=C_p l^(-p)` after enlarging C_p over the remaining bounded
width range. The slowly convergent beta_l does not spoil this statement:
only convergence of the coefficient, not an O(1/L) convergence rate,
is needed for a strict exponent p.

Choosing beta_max below and sufficiently close to 1/sigma proves the
claimed range `p>d+sigma`. Constants and the fixed gate are allowed to
depend on the chosen strict p; no endpoint-uniform claim is present.
Applying Cauchy--Schwarz to the physical near-meeting event gives the
same power for its original-law probability.

## ONC consequence and limits

Replacing ONC's gate by this fixed G_0 and its likelihood exponent by
the new p leaves all short continuation and common-field coarea steps
unchanged. In d=1 this proves the finite-residual exclusion for every
chosen `p>1+sigma`. It is an all-dimensional probability improvement,
but not an all-dimensional crossing theorem.

The cutoff-power calculation is correct:
`2-sigma>sigma(1+sigma)` is equivalent, for positive sigma, to
`sigma<sqrt(3)-1`. ETS6 explicitly treats this only as a comparison of
powers. It correctly retains the unknown classical Hessian coefficient
and the competing lower cutoff imposed by a positive initial deficit.
It also records the right truncation sign: deleting a nonnegative small
residual changes the observable drift to `b-J_small g`, so an upper
drift comparison needs a LOWER bound on that second-difference term.
An upper contact estimate at a source point would not supply it.

No repair is requested for the frozen candidate. The unrestricted
infinite-activity kinetic Holder target remains open.
