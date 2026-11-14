# Root audit of reaction-weighted births and conservative replacement

Date: 2026-11-14 UTC. Reviewer: /root.

Exact sources read in full:

- RWB v1, `../notes/reaction_weighted_balanced_source_and_exact_field_work.md`, blob `f1dcea6c868fc8876b22889db10fe117d922fe9a`.
- BUD v1, `../notes/balanced_physical_replacement_with_uniform_color_deaths.md`, blob `a0e42f909d24d5f7b7c0df864ca3932d45220224`.

Result: **PASS for the displayed source identities, positive-prefix
conservative population, and small-risk lower barrier.** The feedback
population's native linear fidelity and constant fine budget remain
unproved. This written audit is not formal verification or a target
solution.

## Exact reaction selector and receiving mass

With q_i the chi-weighted output density and p_i the ordinary colored
density, q_i<=m_k p_i. The stipulated zero-color conventions are thus
consistent. Multiplying lambda=u q0/p0+(1-u)q1/p1 by p0p1/p gives
q0 u^2+q1(1-u)^2, including the zero cases. Its integral is the exact
centered terminal reaction T_chi.

The identity div(yK_a)=sigma p_a, integrated against the full Student
weight, gives int C_tau chi=sigma int p_a k/z. The outer boundary
vanishes; positive a removes an inner singular boundary. The increment
is independent of the physical parent before observation, so the total
reaction satisfies T_chi<=min(m_k R,sigma P/z). This is an integral
bound, not a conditional estimate on lambda(f).

The division by g(W) in the physical birth cancels its receiving ground.
Both raw output colors are exactly beta a_post lambda. A fresh common
centered convolution preserves equality. Testing against the current
posterior, without refitting, gives source risk between beta m_tau
T_chi/2 and beta m_tau T_chi. Weighted birth intensity is 2 beta T_chi.
For beta proportional to 1/tau it is therefore at most C P/(tau z).

RWB's conditional field-work identity retains the selected receiver
values and all sender terms. The coefficient r_i lambda is not even in
the reference increment. Its selected first difference cannot be paid
by an unselected even second difference. The source correctly declines
to infer a free 1/z improvement from the mean of chi.

## Uniform-color deaths and bounded ground corrections

In BUD the original postbirth population is rescaled once at a common
physical time, then evolved separately for each horizon. Uniform
per-color deaths have rates beta R/P_i (or beta T_chi/P_i for RWB).
Their g mass exactly matches the positive birth mass in that color.
The scalar c_i is the exact average of L_qg divided by P_i, and its
explicit additional source/death cancels the remaining ground drift.
Hence P_i=P/2 is preserved exactly. The principal death rate is the
same in both colors. Every bounded normalization term remains in the
current, with absolute contribution at most C R.

On positive prefixes all rates are finite. Posterior maps multiplied
by their corresponding output masses are locally Lipschitz in colored
total variation. The ground correction is bounded and locally Lipschitz
away from zero color mass, which is fixed here. The original semigroup
and the full-tail source bound therefore give the stated positive mild
population and finite original mass on each prefix. This does not give
a limit population at terminal age zero.

The death risk is beta A_L(R0/P0+R1/P1)=2 beta A_L R/P. Subtracting it
from the same-posterior source lower bound gives
beta m_tau A_L/2 times [1-4R/(m_tau P)]. Thus in the small-risk region
it retains at least beta m_tau A_L/4. Both the unweighted choice
A_L=R and RWB's exact choice A_L=T_chi have the advertised cancellation
rates. No selected-parent death is substituted for this uniform rule.

## The lower barrier and the remaining missing estimate

When the reaction is canceled, dropping the favorable retained forms
gives R_tau<=C R+R/(tau z) in the small-risk region. With
tau=tau_* exp(-z), the derivative of z exp(-C tau)R in z is nonnegative.
The coarse risk is uniformly positive and the proposed barrier stays
strictly inside the small-risk region. Absolute continuity and a
first-crossing argument therefore prove the c/z lower barrier on every
positive prefix. The estimate need not hold outside the small-risk
region to prevent a downward crossing of that smaller barrier.

The conclusion applies to the new horizon-dependent conservative
population. Its fixed weighted mass and critical total event intensity
do not establish the original native decoder fidelity, its weighted
velocity moments, or a common-prior layer cake across horizons. The
exact net selected receiver error minus the uniform dying-particle
error is the outstanding quantity. None of the source/death algebra
provides its required sign or linear bound. Those are mathematical
obligations, rather than missing bookkeeping conventions.
