# Dense focal refinement of a fixed asymptotically sparse kernel loses spatial segregation

Date: 2026-10-28. Author: /root/counterprobe.
Status: auxiliary theorem; separate reconstruction requested.
It complements the earlier dense-focus diagnostics at main commit
334618b78943dc99502a3a640645c4ce9b95ac32, especially DFL5, by allowing
NON-VANISHING total pulse time. Its decisive additional hypothesis is
one fixed asymptotically sparse increment mask.

## SDF1. Exact mask and actual-family theorem

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, T>0. Let a_0 be a constant in
[lambda,Lambda], let H<infinity, and let

    E=union_(j>=1) {r_j<|z|<2r_j},
    r_j decreasing to zero,
    r_j/r_(j+1) -> infinity.                           (SDF1.1)

Changing annular boundary values has no effect. Consider actual
conservative kinetic laws (I_n,X^n,V^n), with literal X'=V or X'=-V,
no continuous velocity martingale, zero symmetric truncation drift,
and predictable even velocity jump multiplier k_n(t,omega,w) in
[lambda,Lambda]. The initial tag is binary and initially measurable.
Assume one uniform initial beta moment for some
0<beta<min(1,sigma).

Suppose there is a predictable scalar c_n(t,omega) such that

    |k_n(t,omega,w)-a_0|
       <= H 1_E(c_n(t,omega) w),                       (SDF1.2)

for dt times probability-a.e. base and a.e. increment. At c_n=0 set the
right side equal to zero. Assume c_n tends to zero in actual physical-time
occupation probability:

    for every epsilon>0,
    E integral_0^T 1_{|c_n(t)|>epsilon}dt ->0.          (SDF1.3)

No BV regularity, no focal product identity, and no small expected drift
debt are assumed. All actual history dependence of k_n and c_n is allowed.
A fixed deterministic schedule with sup_t|c_n(t)|->0 is an important
special case.

Every subsequential tagged actual path/control limit has a predictable
even multiplier k_t(w) in the same stable interval satisfying

    integral |k_t(w)-a_0|^2 |w|^(-d)dw
          <= B:=H^2 |S^(d-1)| log 2
                         for dt times probability-a.e. base. (SDF1.4)

Consequently, by the global-row-budget theorem RGL, any nonzero tagged
spatial occupation of the limit on (0,T) x R^d is equivalent to
Lebesgue measure there. In particular, if both limiting tag masses are
positive, the tags cannot be separated by a physical-time Borel spatial
classifier.

This does NOT say that the tagged spatial endpoints at the finite
refinement stages are nonsingular. They may be singular at every
prescribed finite grid, exactly as in FRC. It says that the full limiting
physical-time occupations cannot retain that separation.

## SDF2. Any fixed annulus eventually sees at most one source shell

Fix R>1 and put A_R={R^(-1)<|w|<R}. Since r_j/r_(j+1)->infinity, choose
J=J(R) such that

    r_j/(2 r_(j+1)) > R^2,           j>=J.             (SDF2.1)

Choose epsilon_R>0 small enough that epsilon_R R<r_J. If
0<|c|<=epsilon_R, the scaled annulus c A_R has outer radius at most
epsilon_R R and therefore can intersect only shells with indices
strictly larger than or equal to J (shrinking epsilon_R handles any
boundary convention). Its outer/inner radius ratio is R^2.

It cannot meet two distinct such shells: meeting adjacent shells j,j+1
would require its ratio to be at least r_j/(2r_(j+1)), contradicting
(SDF2.1). Meeting nonadjacent shells requires an even larger ratio.
Thus at most one source shell meets c A_R.

The logarithmic measure is invariant under every nonzero scalar
dilation, including reflection. The logarithmic mass of one source shell
is |S^(d-1)| log 2. Therefore, directly from (SDF1.2),

    integral_(A_R)|k_n-a_0|^2 dmu_log <= B             (SDF2.2)

whenever |c_n|<=epsilon_R. At c_n=0 the integral is zero. This estimate
is uniform in the actual state, time, history, coefficient oscillation,
and the identity of the visible shell.

The full coefficient rows need not have finite global square budget at
any finite n. The fixed-annulus estimate becomes uniform only after the
radial dilation tends to zero, and only then is R allowed to increase.

## SDF3. Closed relaxed controls retain the global budget

Use the compact control space

    U={u in L_infinity(m): lambda<=u<=Lambda, u even},
    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw,

with its metrizable weak-star topology. Retain

    eta_n(dt,du)=dt delta_(k_n(t))(du)

jointly with the tagged phase path. Uniform stable moment and
stopping-time increment bounds give the actual path tightness; the
control measures have compact state space and fixed time marginal dt.

For fixed R, the map

    F_R(u)=integral_(A_R)|u-a_0|^2 dmu_log

is lower semicontinuous by weak L2 lower semicontinuity on that compact
annulus. Hence C_R={u:F_R(u)<=B} is closed. The expected control
occupation Pi_n=E eta_n has total mass T, and SDF2 plus SDF1.3 gives

    Pi_n([0,T] x C_R)>=T-
        E integral_0^T 1_{|c_n|>epsilon_R}dt ->T.

For any joint limit eta, Pi_n converges weakly to Pi=E eta.
Closed-set Portmanteau gives Pi([0,T] x C_R)=T. Thus eta is supported
on C_R almost surely, at almost every time. Intersect over R=2,3,...
and use monotone convergence to obtain

    integral |u-a_0|^2 dmu_log<=B
                                  for eta-a.e. control, a.s. (SDF3.1)

Disintegrate eta=dt q_t and take its predictable barycenter
k_t=integral u q_t(du). Jensen on each compact annulus, followed by
monotone convergence, proves (SDF1.4). This is the same closed-convex
actual-control argument as RWC, except the finite-stage constraint may
fail on an occupation set whose expected time tends to zero.

The smooth-test martingale passage uses only the retained actual
controls: its generator is jointly continuous in the phase point and
the weak-star control, and the control measure has atomless time
marginal. The small-jump second moment below epsilon is bounded by
C epsilon^(2-sigma), so no additional Brownian velocity covariance
appears. The transport integral passes by path compactness. These are
the RWC4/MRP4 actual-law arguments, not a pointwise passage through a
discontinuous state coefficient.

No common limiting Borel coefficient for the two tags is assumed or
needed for this conclusion.

## SDF4. Why spatial carrier tightness must fail in such a refinement

Each limiting tag branch with positive mass retains the stable
characteristics, the global row budget, and a finite initial beta moment.
RGL2, using EAD with rank-one factor a_0, gives absolute continuity of its
phase and spatial occupations. RGL3 gives strictly positive occupation
of every positive-Lebesgue-measure spatial spacetime set inside every
positive interior time interval. Consequently its projected occupation
is equivalent to dt dx on (0,T) x R^d. Both nonzero branches therefore
overlap there and cannot support an immutable nontrivial spatial label.

In particular, a sequence satisfying SDF1 cannot also possess a
uniformly retained continuous separator for its full tagged spatial
spacetime occupations that forces disjoint limiting carriers. Likewise,
uniform inner tightness in fixed disjoint spacetime carriers would be
incompatible with the conclusion. These are precisely the missing
closedness payments isolated in DFL2--4. SDF proves that they cannot
be supplied for the fixed asymptotically sparse dilation architecture.

This conclusion is about tagged path/control limits. It does not assert
total-variation convergence of the finite-stage occupations; weak limits
of singular endpoints remain entirely possible.

## SDF5. Application to buffered KES pulses and exact limitations

The nonkinetic KES antecedent has one constant baseline a_* and bounded
state-dependent cosine perturbations on shells
1/n_j<|z|<2/n_j. Borel gluing of the two translated occupation carriers
changes the base dependence, but does not change those increment shells.
Its Haar reset is an extracted original subchannel, not an added
perturbation of the multiplier.

The adaptive finite-shell construction permits every new n_j to be chosen
arbitrarily large after the old finite list. Thus it may additionally
impose n_(j+1)/n_j -> infinity, without changing its established
nonkinetic segregation conclusion. This statement is about a permitted
choice of the antecedent; no uninspected existing numerical list is
silently declared superlacunary.

For a focal pulse ending at T_j, the multiplier is

    khat(x+(T_j-t)v,(T_j-t)w).

Its deviation from a_* is supported precisely where c(t)w belongs to the
fixed mask E, with c(t)=T_j-t. Free buffers use a_*, so take c=0 there.
If the maximum pulse length in a finite-grid refinement tends to zero,
SDF1.3 holds regardless of the TOTAL physical duration of the pulses.
All tag selections and conditional entrance laws may be retained. Hence
every actual subsequential limit obeys the global budget (SDF1.4), and
the finite-grid endpoint carriers cannot become an all-time spatial
classifier in that limit.

This is complementary to DFL5, which covers arbitrary perturbations
whose total active physical time vanishes. SDF permits full-time pulse
activity but requires one fixed asymptotically sparse radial mask.

Not covered: a non-sparse original shell mask; a different mask at every
refinement without a uniform asymptotic separation condition; pulsewise
increment rescalings that prevent the effective c/b from tending to zero;
or a different non-focal actual-law construction. The original classical
Hölder target remains unresolved. A counterexample would in addition
need its own classical-solution/solution-selection interface.

## Sources and reconciliation

- RWC: row_window_relaxed_control_compactness.md (closed convex controls).
- RGL: row_global_budget_label_rigidity.md (actual entropy and communication).
- EAD: ../2026-10-28-window/entropy_approximation_square_dini.md.
- FRC: ../2026-10-28-window/counterexample_probe_focal_restart_obstruction.md,
  blob 504442f6b83ac9594dddb5b5fa74ddca3934197a at main 334618b.
- DFL: ../2026-10-28-window/counterexample_probe_dense_focal_limit_obligations.md,
  blob 64cc8875a2b0994a28e01074a135ac6f76abf731 at main 334618b.
- The nonkinetic input's shell form, arbitrary-large-next-frequency choice,
  and unchanged mask under gluing are recorded in the freshly read
  counterexample_probe_nonkinetic_segregation_input_audit.md,
  blob 5d6c4e72c7cc39b886cdf0430f6423f6fd67cb30 at main 334618b.

The FCR/FDB notes in this continuation concern the product-coordinate
drift/reset debt. FRC's buffered multiple-focus construction pays actual
restarts and is not contradicted by those notes. SDF instead rules out
retention of physical-time spatial segregation in a specific dense
refinement limit, even if every finite restart is valid.

