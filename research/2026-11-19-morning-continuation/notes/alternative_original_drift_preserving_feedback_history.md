# Original-drift-preserving posterior feedback and its actual history resources

Date: 19 November 2026 UTC. Author: `/root/alternative`, following
`/root`'s original-curvature equality proposal.
Identifier: **ODP32**, version 1.1.
Status: fixed-stage actual feedback construction, exact constrained
dual, and same-history source budgets. The endpoint comparison remains
open. No target theorem is asserted.

The new constraint preserves the action of the ORIGINAL PDE on W,
rather than merely preserving a chosen convex feature mass. This gives
an actual approximate martingale and native height/fidelity budgets on
the posterior-selected law. The price is that ECF's unrestricted
absolute-curvature gain becomes a distance from the original W
curvature. These are both retained in the final interface.

## 1. Exact sources and the fixed experiment

Read completely at this use point:

- PSD32, `alternative_posterior_source_selector_exact_dual.md`,
  blob `8599bc4a6f86d340695f19c5cda88bb15166295b`;
- ECF32, `receiving_endogenous_exponential_full_curvature_feedback.md`,
  blob `3a84d5367bb3d220339101375361627eabb25540`, with independent
  audit `bfffc79532c982ca8283c32a058c77fb4932c044`;
- PFC32 v1.1, `1564ce77441c9849912e893879daee284b4f9298`, and
  HTF32, `8c359688b21e016dd83c601d166f294e15687eb4`;
- OBC28,
  `../../2026-11-17-evening-continuation/notes/receiving_optimized_backprojection_finite_population_tests.md`,
  `4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed`;
- QSD,
  `../../2026-11-15-continuation/notes/spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md`,
  `b2a3a73f191efa766fc21411a36ad74e2e478f8c`.

PSD already gives the exact common-state source-constrained selector
dual. QSD already uses genuine harmonic-field martingale and full
square-work identities on its own actual law. OBC already prevents
inferring a favorable current from full-curvature optimization alone.
Here the additional point is to REALIZE a posterior feedback while
preserving the original W drift, and to put its dual and actual
history resources in one ledger.

Use exactly ECF's classical W_j, original comparison row k_*, source
box U_j, common nonnegative barrier B_j, and two endogenous fields

    TW_j+L_(k_*)W_j=f_j, |f_j|<=h_j,
    lambda<=k_*<=Lambda,
    F_0=W_j+B_j, F_1=1-W_j+B_j,
    g_i=exp(-kappa F_i), kappa=theta/alpha,
    ell=lambda/2, U=Lambda+lambda/2.                 (ODP1)

The global bounds `F_i>=0`, `B_j>=0`, `g_i<=1`, the true receiving
g_i bound, and `(T+L_q)B_j<=0` for every even ell<=q<=U are the
same deterministic inputs as in ECF. Keep its STC observer, output
padding, declared age family omega_t, and full aggregate coefficient
c_M in ECF9. In particular c_M contains the true receivers of both
features and is integrated over the age family only ONCE.

Choose its fixed logarithmic clock gamma at the outset for EVERY
row bounded by U=Lambda+lambda/2, not only for the original k_*.
Then choose theta>4 sigma gamma and the corresponding age family.
This harmless larger structural clock covers both current organizations
in Section 7 without changing the feedback's weights afterward.

## 2. One equality constraint and its exact dual

Fix a time and live original state and a finite symmetric annulus
`A={rho<|w|<R}`. All integrals in this section are over A with nu.
Put

    a(w)=delta_w^2 W_j(t,z),
    u(w)=q(w)-k_*(t,z,w),
    l(w)=ell-k_*(t,z,w),  r(w)=U-k_*(t,z,w).

Then `l<=-lambda/2<0<lambda/2<=r` everywhere. Impose the ORIGINAL
drift equality

    int a(w)u(w)nu(dw)=0.                            (ODP2)

The zero control u=0 is feasible. For integrable even c,a define

    D(c,a)=sup { (1/2)int c u nu:
                       l<=u<=r, int a u nu=0 }.

With x_-:=max(-x,0), the exact dual is

    D(c,a)=inf_(tau in R) (1/2)int
          [r(c-tau a)_+ +(-l)(c-tau a)_-]nu.         (ODP3)

When a is not zero in L1, the objective on the right is coercive:
it is at least `(lambda/4)(|tau| int|a|-int|c|)`. Hence it has a
finite minimizing tau. The pointwise maximizers for c-tau a use r
on the positive set and l on the negative set. At a minimizing tau,
the left/right derivatives of this convex scalar objective straddle
zero. A relaxed selection on the tie set `c=tau a` therefore makes
`int a u=0` exactly. One common interpolation between the two extreme
tie choices fills the intervening integral, including atoms. Equality
in the pointwise support inequality then proves ODP3. If a=0 a.e.,
there is no constraint and the formula is immediate.

In particular

    D(c,a)>=(lambda/4)inf_(tau in R)int|c-tau a|nu.  (ODP4)

The gain detects the component of the backprojected current curvature
outside the one-dimensional span of the original W curvature. It does
not retain ECF's unrestricted `lambda int|c|/4` gain. No original
material tangent is changed in deriving this statement.

## 3. A measurable regularized selector with the needed stability

Let `r0(w)=min(|w|^2,1)` and eta>0. On the same constraint set maximize

    (1/2)int c_M u nu -(eta/2)int r0 u^2 nu.         (ODP5)

This is the unique Hilbert projection problem in `L2(A,r0 nu)`:
project `c_M/(2eta r0)` onto the closed convex set in ODP2 and the
pointwise interval [l,r]. All vectors are square integrable on this
fixed annulus. A scalar multiplier also describes the unique answer:

    u_eta,tau(w)=clip_[l(w),r(w)]
                     [(c_M(w)-2tau a(w))/(2eta r0(w))]. (ODP6)

The integral of a times this control is continuous and nonincreasing
in tau. If a is nonzero, its limits at the two infinities have strict
opposite signs because both interval margins are positive. Choose the
first zero, equivalently the infimum of rational thresholds where the
integral is nonpositive. If the zero set is an interval, every point
in it gives the same unique projected control. If a=0 a.e., set tau=0.
These descriptions prove Borel dependence on the fixed state/time
parameters and on the Borel coefficient c_M. The row is even in w.

For two candidate marginal laws M,N, the admissible convex set is
the SAME: it depends on W_j and k_*, not on their posteriors.
The projection variational inequalities give the contraction

    ||u_eta^M-u_eta^N||_(L2(r0 nu))
       <=(1/(2eta)) ||(c_M-c_N)/r0||_(L2(r0 nu)).  (ODP7)

ECF's controlled-compact TV bound for c_M and Cauchy--Schwarz on
the fixed annulus therefore give a finite integrated TV-Lipschitz
bound for the accepted proposal kernel. Constants may depend on j,
rho,R,eta,padding and the fixed native parameters.

The weighted regularization has a full-mark error, rather than an
annulus-count error. Since |u|<=Lambda, its actual linear gain obeys

    (1/2)int c_M u_eta nu
        >=D(c_M,a)-C eta int r0 nu,
    (1/2)int c_M u_eta nu>=0.                        (ODP8)

The first statement compares with an unregularized optimizer, and
the second follows by testing u=0 in ODP5. The full integral of r0
is finite for sigma<2, uniformly in the chosen annulus.

## 4. Deterministic exterior debt and an actual posterior law

Use q=k_*+u_eta on A and q=ell on its complement. A sharp annular
indicator is permissible here: the finite-proposal construction needs
a Borel acceptance probability, not mark differentiability. It can
also be given a fixed smooth state cutoff equal to one on the entire
live box; that cutoff has no effect before the true stop.

For every live sender the full original drift difference is

    d_j(t,z)=(1/2)int_(A^c)(ell-k_*)delta_w^2 W_j nu,
    (T+L_q)W_j=f_j+d_j.                              (ODP9)

At each classical stage, uniformly on the live source compact,

    |d_j|<=C_j rho^(2-sigma)+C M_j R^(-sigma).      (ODP10)

The first term is the original local C2 bound; the second uses the
global classical bound |W_j|<=M_j and keeps both true outer receivers.
Choose rho_j and R_j^mark deterministically so that the bound is at
most epsilon_j^W->0. Simultaneously use ECF10--11 to make the
outside-annulus CURRENT comparison debt at most epsilon_j^c->0.
There is no conflict: the inner and outer cutoffs may be made smaller
and larger at every fixed stage. All original physical marks still
belong to the constant-ell baseline.

The full row always lies in [ell,U]. On the annulus, its excess over
ell lies in [0,Lambda]. Add finite proposals of rate Lambda nu(A)
to the actual full constant-ell kinetic baseline, with acceptance
`(q_M-ell)/Lambda`. Keep actual true-exit receiver/time records.
ODP7 supplies the integrated TV-Lipschitz estimate, and the positive
renewal proof of PFC/ECF gives one ACTUAL self-consistent marginal
flow and its interlaced common law. The feedback uses its own padded
posterior. No original-law density or martingale-law existence under
the merely measurable row k_* is assumed.

At each fixed alpha and declared positive age floor, let the output
padding, eta_j, epsilon_j^W and epsilon_j^c tend to zero first in j.
The actual-law constants may diverge. This does not change ECF's
native order: the fine floor remains fixed before that first limit.

## 5. Actual original-field, height, and fidelity budgets

Put e_j=h_j+epsilon_j^W. On the just constructed law, (ODP9) is a
genuine semimartingale drift identity with error bounded by e_j.
For either original own field,

    (T+L_q)F_i<=e_j-R_B^q,
    R_B^q:=-(T+L_q)B_j>=0.                          (ODP11)

These are actual-row statements, derived from ODP2 and the known
barrier. They do not import a source estimate from the k_* law.

For analysis only, label the initial two-atom mixture by its original
anchor I. This immutable label never enters the feedback. At that
anchor the corresponding F_I has mean at most C_H alpha+o_j(1).
For every bounded stop before the true box exit, nonnegativity and
Dynkin's inequality give

    E F_I(stopped state)+E int R_B^q dt
           <=C_H alpha+o_j(1)+e_j H_phys.           (ODP12)

The fields are of subcritical growth and the actual row has the
uniform upper stable bound. Fixed-stage localization is therefore
removed by the same subcritical maximal-moment/class-D argument as
for the original barrier constructions. The literal unbounded exit
value is retained in ODP12. It is never replaced by a compact receiver.

Since B_j>=0 and the fields are globally nonnegative,

    |clip_[0,1]W_j-I|<=F_I

at every actual state. Thus ODP12 supplies O(alpha) clipped fidelity
on THIS posterior feedback law, uniformly over its physical horizon
after the first j limit. It is a conclusion of the drift equality,
not an assumed transfer of CPB fidelity.

There is also a full original square-work budget. The deterministic
barrier bounds the outward overshoot
`O_j=(-W_j)_+ +(W_j-1)_+` by B_j. Its squared expectation under any
of these upper-row laws is `O_H(alpha^2)+o_j(1)`: write
`Q^alpha-1<=alpha log(Q)Q^alpha`. Since Q grows quadratically in
velocity, squaring this bound requires a moment with exponent
4alpha plus logarithmic slack, not merely 2alpha. The inherited
choice alpha<=beta/8, with beta<min(1,sigma), leaves enough slack
to bound the squared logarithm by the same uniform beta moment.
Retain also the
cutoff term `M_j^2 P(sup|Z|>=R_j)=o_j(1)`. Hence

    E(W_j-I)^2<=2E F_I+2E B_j^2<=C_H alpha+o_j(1).

Apply the actual quadratic semimartingale identity to W_j-I, using
ODP9 and its same literal exit. The residual is bounded by e_j times
the uniformly integrable first moment. Consequently

    E int_(before true exit) int q(t,Z_t,w)
              |W_j(t,Z_t+D0w)-W_j(t,Z_t)|^2 nu(dw)dt
                                  <=C_H alpha+o_j(1). (ODP13)

Every inner and outer mark is included. This is a squared-increment
resource; it is NOT a bound on the absolute paired curvature A_W,
nor a bound on the absolute material derivative TW_j.

## 6. Both feature masses and a genuine convex-capacity budget

The exact exponential formula under the ACTUAL row q and ODP11 gives

    (T+L_q)g_i >= -kappa e_j g_i
       +g_i[kappa R_B^q
                    +int q Phi(g_i'/g_i)nu(dw)],
    Phi(s)=s-1-log s>=0.                            (ODP14)

Let m_i(t)=E[1_(t<tau_j)g_i(t,Z_t)] for the untagged population.
Every true receiving value is bounded by eta_(alpha,j). Thus

    m_i(t)>=m_i(0)-kappa e_j H_phys-eta_(alpha,j).   (ODP15)

In particular BOTH observed feature populations keep structural
positive mass at every physical time, for fixed theta, after the
fixed-alpha classical limit. The coarse birth argument alone would
not have supplied this history statement for unrestricted ECF feedback.

There is an exact total capacity. Since F_0+F_1=1+2B_j>=1 and
0<g_i<=1,

    g_0+g_1<=1+g_0g_1<=1+exp(-kappa).

Integrating ODP14 to a genuine bounded stop, retaining its literal
postvalue, therefore gives

    E int sum_i g_i[kappa R_B^q
                    +int q Phi(g_i'/g_i)nu(dw)]dt
      <=1+exp(-kappa)-m_0(0)-m_1(0)
                                  +2kappa e_j H_phys. (ODP16)

The initial right side need not vanish: the original DFB barrier
has a priced normalized birth. Equation ODP16 is nevertheless a
genuine SAME-history bound on both full convex receiving remainders
and the actual barrier work. An arbitrary frozen bad-current example
cannot be repeated over time without respecting this capacity and
ODP12--13. No assertion that these bounds already exclude every such
history is made.

## 7. The current gate and the exact new remaining resource

There are two legitimate organizations of the same current.

First, keep ECF's original-k_* source identity. Its additional
age-integrated comparison gain is now bounded below, up to the
vanishing regularization and exterior debts, by

    (lambda/4) int dt int mu_t(dz)
          inf_(tau in R) int_(A_j)
             |c_M(t,z,w)-tau delta_w^2 W_j(t,z)|nu(dw). (ODP17)

This is weaker than ECF's unrestricted gain but comes with the
actual source resources ODP12--16. The original PDE tangent remains
exactly the one in ECF17--18.

Alternatively use ODP11 directly and write the bounded exponential
current with its ACTUAL-q reserve from ODP14. That is a legal
same-row source organization, with the same STC causal endpoint,
padding terms, and endogenous fine-face product. One must not add
ODP17 to that reorganized actual-q reserve as a second independent
gain: the two forms already describe the same original current.

The fine face still uses the pointwise product ECF20 and needs no
fidelity hypothesis. The new fidelity, square work, persistent mass,
and capacity bounds are available HISTORY constraints for the one
remaining endpoint comparison. All exterior, residual, regularization,
padding, and true-box debts vanish first at fixed alpha and fixed age
floor, exactly as above. No equality for a limiting rough generator
is assigned without that ordered passage.

The next concrete test is whether the component of the current
curvature parallel to delta^2 W, which is not detected by ODP17,
can be paid using the actual martingale/square/capacity resources
ODP12--16. A generic frozen dual or endpoint bound is insufficient;
this note makes the missing time-dependent resource explicit rather
than claiming its payment.
