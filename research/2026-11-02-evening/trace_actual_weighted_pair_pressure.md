# Actual full-row weighted pair pressure above jump order one

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary derivation; independent audit requested.
Scope: one spatial and velocity dimension, 1<sigma<2. No ordinary
velocity-graph hypothesis, bounded-jump replacement or global second
velocity moment is assumed. This extends a limited part of the old
WCP/PWM pressure payment to the actual un-killed full stable row.

## AWP1. A product test for two independent actual paths

Let (X,V) and (X',V') be independent copies of an actual kinetic law on
[0,T] satisfying the hypotheses of LVM: X'=V, even predictable stable
upper row, zero symmetric-truncation drift, and bounded initial velocity.
The original lower row, if present, is retained. Set

    D=X-X',       W=V-V'.

Fix 0<=r<sigma-1 and define

    Phi_r(v,v')=(v-v')(1+v^2+v'^2)^(r/2).

Its growth degree is beta=1+r<sigma. On R^2 its derivatives obey

    |D^j Phi_r(v,v')|<=C(1+|(v,v')|)^(beta-j), j=0,1,2.

The generator of the independent pair is the sum of its two actual
one-coordinate velocity jump generators. Each is increment-even and
has the original stable upper bound. The same inner/outer mark split
as LVM1, now at a=(1+|(v,v')|)/2, gives

    |L_pair Phi_r(v,v')|
                 <=C(1+|(v,v')|)^(beta-sigma)<=C.    (AWP1.1)

Below a use the full Hessian bound along the relevant coordinate segment;
above a every value of Phi_r is bounded by C|w|^beta. The respective
integrals are bounded by C(1+|(v,v')|)^(beta-sigma). The pair's maximal
beta moment is finite by the actual weak-sigma maximal tail and a union
bound, so E sup|Phi_r(V,V')| is structurally bounded as well.

For nonnegative compact smooth phi, let
F(y)=integral_(-infinity)^y phi(z)dz. Apply the localized product formula
to F(D_t)Phi_r(V_t,V'_t). Its continuous transport contribution is

    W_t Phi_r(V_t,V'_t)phi(D_t)
       =W_t^2(1+V_t^2+V_t'^2)^(r/2)phi(D_t)>=0.

The endpoint and generator terms are bounded by C||phi||_1, uniformly
in the martingale localization. Fatou, exactly as in LVM1, yields

    E integral_0^T W_t^2(1+V_t^2+V_t'^2)^(r/2)
                                  phi(X_t-X'_t)dt
                         <=C_r ||phi||_1.           (AWP1.2)

Thus the displayed positive time-collapsed measure in the difference
position has a bounded density. In particular, for every positive
probability smoothing kernel g_epsilon,

    E integral_0^T g_epsilon(X_t-X'_t)(V_t-V'_t)^2
                           (1+V_t^2+V_t'^2)^(r/2)dt
                                  <=C_r,            (AWP1.3)

uniformly in epsilon. The claim follows for noncompact kernels by
nonnegative approximation against the already dominated measure.
It is a difference-position occupation bound, not a joint time/position
density assertion.

## AWP2. Observed pressure has a positive velocity-label moment

Take g_epsilon to be the centered Gaussian density of variance epsilon^2.
For the actual spatial observation Y=X+epsilon N, let p_epsilon(t,x)
be its density and nu_(epsilon,t,x) the conditional actual velocity law.
Define the positive two-velocity pressure measure

    dLambda_epsilon(t,x,v,v')
      =(1/2)p_epsilon(t,x)^2(v-v')^2
           nu_(epsilon,t,x)(dv)nu_(epsilon,t,x)(dv')dt dx.

The Gaussian overlap identity gives exactly

    integral (1+v^2+v'^2)^(r/2) dLambda_epsilon
       =(1/2)E integral_0^T g_(sqrt(2)epsilon)(X_t-X'_t)
              (V_t-V'_t)^2(1+V_t^2+V_t'^2)^(r/2)dt
       <=C_r.                                      (AWP2.1)

This uses two independent actual paths and then one synchronized observed
position; neither conditional velocity density nor phase absolute
continuity is required. The ordinary conditional velocity law itself
may be singular.

For every 0<r<sigma-1, consequently,

    Lambda_epsilon({|v|+|v'|>R})<=C_r R^(-r), R>=1. (AWP2.2)

The pressure labels are uniformly tight, and bounded continuous pressure
tests can pass their velocity tails. Any fixed bounded immutable color
weight, or other bounded multiplier of this positive measure, has the
same domination. This is not an automatic statement for a derivative of
a restricted current, or for an unbounded source/entropy clock tag.

## AWP3. The precise pressure obligations still not paid

The available exponent is r<sigma-1<1. It does not pay a linear factor
1+|v|+|v'| in the pressure measure, the higher pressure-label moments in
PPA's W1,2 entropy lift, or an inverse gap 1/|v-v'|. EMD's first vector
component and its signed tag-difference term therefore retain their
previous obligations. Present velocity-label tightness also does not
automatically pay a future-path supremum weight.

AWP does not identify the epsilon limit with a transverse-crossing
measure; such an identification still requires the exact meeting,
tangency and trace arguments of the chosen route. It supplies a uniform
positive tube bound and its velocity-label tails before that step.
No spatial tightness of the entire pressure family at infinity is asserted
from AWP2 alone; local chart extractions may use the bound directly.

The relevance to the current investigation is that bounded immutable-label
pressure probes can now retain the full actual stable row at sigma>1,
without importing a bounded-jump law or an unavailable global velocity
moment. The macro spatial-color covariance and the target Hölder estimate
remain unresolved.

## Provenance correction after exact source recovery

`trace_pressure_scope_reconciliation.md` records the recovered MAP8 and
WCP1--8 full-tail H^p scope. The sigma>1 actual local-second-moment,
convex-potential and low pressure-label-moment consequences were already
paid there, without deleting large jumps. Any earlier wording suggesting
that those particular interfaces were newly extended from bounded jumps
is superseded by that reconciliation. The derivations here remain valid;
no new singular-carrier or whole-graph exclusion follows from them.
