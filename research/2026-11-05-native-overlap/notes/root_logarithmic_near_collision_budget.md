# A native receiving budget controls logarithmic spatial near-collisions

Date: 2026-11-05. Author: `/root`.
Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This is an integrated consequence of the sharp native modulus and the
actual selected-path receiving ledger. It does not prove endpoint coverage
or forbid an isolated transverse crossing.

## 1. Inputs and relation to earlier projected separation

Let `sigma=2s`, `p=1+sigma`, and

    rho_0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/p))^(1/8).

The exact gauge is STF1, source
`same_time_sharp_failure_profiles_20261027a.md`, blob
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`. FLR, blob
`9b1d427185a693d19b7930ff652bf8a839cddb37`, gives the finite-level
separation. NPC4 and QPS already prove fixed-contact projected separation
from controlled receiving fibers. The result here records the time-integrated
version with the actual NET/RTP selected occupation and moving positions.

Use one common native sequence with `alpha_j->0`, sharp same-time seminorm
at most `1+kappa_j` on all compacts in use, and `kappa_j/alpha_j->0`.
The positive fields are

    h_{j,0}=W_j/alpha_j+B_j,
    h_{j,1}=(1-W_j)/alpha_j+B_j,

where `B_j>=0`, `h_{j,i}>=0`, and their original row satisfies
`T h_{j,i}+L_{k_j}h_{j,i}<=a_j(t)` on the selected source compact.
LPB or the new merged barrier provides such fields, with the explicitly
stated native exterior order. All time horizons and radii below are fixed
before taking the native index.

For each color suppose an actual NET-selected path is retained, with
position `X_{j,i}(t)`, envelope deficit `D_{j,i}(t)`, quadratic strength
`b_i>0`, and active-input distribution `mu_{j,i,t}`. The hypotheses are
exactly RTP's selected ledger, not arbitrary convexified paths. Assume
`|v|<=V_*` on every active input, `D_{j,i}<=M_i`, and the paths stay in one
fixed compact on `[0,H]`. Fixed NET parameters and its Bihari estimate
supply these bounds in its stated class.

Fix a common absolute receiving ball `B_R`, `R>0`, and choose
`R_*>R+V_*` BEFORE j. Put

    P_{j,i}(t,x,v)=int_{|q|<=R_*}(delta_q^2 h_{j,i})_+ nu(dq).

The retained selected ledger is

    D_{j,i}(H)+c lambda int_0^H int P_{j,i} dmu_{j,i,t} dt
      <=D_{j,i}(0)+C int_0^H
          [(a_j(t))_++b_i^(sigma/2)D_{j,i}(t)^(1-sigma/2)]dt.

This is RTP1, source `challenge_receiver_transport_path_budget.md`, blob
`4a656ef93b518a429a7f19045ce1d8b5c58e53ec`, with its fixed-finite-radius
scope retained. No positive Borel far-tail passage is added.

## 2. Actual receiving averages on the moving spatial fiber

At any actual active source v and any u in `B_R`, nonnegativity of the
opposite receiver gives

    h_{j,i}(t,X_{j,i},u)
      <=(delta_{u-v}^2 h_{j,i}(t,X_{j,i},v))_+ +2D_{j,i}(t).

Indeed the centered difference is the left value plus the opposite
receiver minus twice the source, and the source height is at most D.
Since `|u-v|<R_*`, integration and the lower stable weight give

    int_{B_R} h_{j,i}(t,X_{j,i},u)du
      <=R_*^(d+sigma) P_{j,i}(t,X_{j,i},v)
           +2|B_R|D_{j,i}(t).

Average this inequality over the ACTUAL active-input distribution. The
left side is the same for all active v because X is common. Therefore

    int_0^H int_{B_R} h_{j,i}(t,X_{j,i},u)du dt <=mathcal B_{j,i},

where one admissible bound is

    mathcal B_{j,i}
      =R_*^(d+sigma)/(c lambda)
         {D_{j,i}(0)+C int_0^H
            [(a_j)_++b_i^(sigma/2)D_{j,i}^(1-sigma/2)]dt}
         +2|B_R| int_0^H D_{j,i}(t)dt.                 (LNC1)

In particular these bounds are uniform in j under the stated fixed
parameters. This estimate concerns the literal receiving h values.

## 3. The exact spatial logarithm

At any common time t and common velocity u, the complementary-deficit
identity and nonnegative barriers give

    1-alpha_j[h_{j,0}(t,X_{j,0},u)+h_{j,1}(t,X_{j,1},u)]
      <=W_j(t,X_{j,1},u)-W_j(t,X_{j,0},u)
      <=(1+kappa_j)|X_{j,1}-X_{j,0}|^(alpha_j/p).

If `delta_j=|X_{j,1}-X_{j,0}|<=1`, it follows that

    h_{j,0}+h_{j,1}
      >=[1-delta_j^(alpha_j/p)]/alpha_j-kappa_j/alpha_j.

For `delta_j>1`, the nonnegative sum bounds zero. Thus for

    F_alpha(r)=(1-r^(alpha/p))/alpha   if 0<=r<=1,
               0                         if r>1,

we have uniformly in the common receiver

    F_{alpha_j}(delta_j)
      <=h_{j,0}+h_{j,1}+kappa_j/alpha_j.

Integrating first in the COMMON receiving ball and then in time yields

    int_0^H F_{alpha_j}(delta_j(t))dt
      <=(mathcal B_{j,0}+mathcal B_{j,1})/|B_R|
         +H kappa_j/alpha_j.                            (LNC2)

The same common velocity is essential. Separate averages at unrelated
receiver velocities would not eliminate the velocity part of rho_0.

## 4. Limit and quantitative near-collision estimate

Pass to a subsequence along which the bounded-speed selected positions
converge uniformly to `X_i`. No convergence of the active distributions
is needed for this step. Set `delta(t)=|X_1(t)-X_0(t)|`.

For `r_j->r>0`, `alpha_j->0`, the preceding F converges to
`p^(-1)log^+(1/r)`. If `r_j->0`, its liminf is infinity: write
`L_j=p^(-1)log(1/r_j)->infinity` and observe

    (1-exp(-alpha_j L_j))/alpha_j
      >=c min(L_j,1/alpha_j)->infinity.

Fatou's lemma and (LNC2) therefore prove

    int_0^H log^+(1/|X_1(t)-X_0(t)|)dt
      <=p liminf_j(mathcal B_{j,0}+mathcal B_{j,1})/|B_R|.
                                                               (LNC3)

The right side may equivalently be replaced by any uniform upper bound
on the two B budgets. Consequently, for `0<epsilon<1`,

    |{t in [0,H]: |X_1(t)-X_0(t)|<epsilon}|
      <= p B / (|B_R| log(1/epsilon)),                  (LNC4)

where `B>=liminf_j(mathcal B_{j,0}+mathcal B_{j,1})` is a bound valid
on the chosen convergent subsequence. In particular the two selected
positions cannot coincide on a set of positive Lebesgue time measure.

## 5. Exact limit of the conclusion and next test

For a transverse scalar crossing `delta(t)=a|t-t_*|`, the integral of
`log^+(1/delta)` near `t_*` is finite. Thus (LNC3) does NOT exclude one
crossing, justify a crossing trace, prove contact projection overlap, or
make a discontinuous endpoint selection continuous. It is a quantitative
ordinary-time restriction stronger than simply omitting collision times.

With the merged barrier, the additive-source part of (LNC1), after the
native limit at fixed H, is `O(log(2+H))`. The envelope D and negative
quadratic-curvature terms remain and cannot be relabeled logarithmic
without a separate relative-minimum estimate.

NEXT EXECUTABLE TEST: combine the relative-minimum selected ledger with
this receiving calculation, retaining the full positive defect measure
of the minimum. Determine whether a geometric coverage construction
forces a divergent logarithmic near-collision cost. The present proof
supplies the cost; it does not supply that geometric divergence.
