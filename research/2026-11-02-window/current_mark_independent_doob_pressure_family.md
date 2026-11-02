# Bounded count-label tilts preserve the actual even row and polarize its pressure

Date: 2026-11-02. Author: /root/signed_current. Status: exact actual-law
family and mixed-pressure identities; independent audit requested.
The regular-pressure TAG anchor remains an additional obligation.
Reapplying the velocity endpoint anchor alone does not prove it.

## MDF1. A bounded terminal count-label likelihood

Use ASP's ORIGINAL actual bounded-jump law on [0,T], with genuine
constant-rate A count N of rate lambda and its compact even mark law
Gamma. Let

 B_h(s)=sum_(tau<=s) h^(-1)exp(-(s-tau)/h).

The count increments retain their deterministic intensity relative to
the full actual history. Future A increments are Poisson and independent
of that past. Thus B_h has its scalar shot-noise transition semigroup
P_l, even though the future physical state depends on the same births
and on all remaining rows.

Fix a bounded Borel terminal function f satisfying

                  0<c<=f<=C<infinity,

and set

 D_s=E[f(B_h(T))|F_s]=P_(T-s)f(B_h(s)),
 Z=E f(B_h(T)),        dQ^f/dP=f(B_h(T))/Z.          (MDF1)

The density process D_s/Z stays between c/C and C/c. It changes only
through the A count and the associated predictable compensating drift.
At an A event its receiving value is

 D_s^+=P_(T-s)f(B_h(s-)+1/h).                       (MDF2)

The jump D_s^+-D_(s-) is independent of the actual mark w, conditional
on the pre-event history. At every other physical jump D has no jump.

No differentiability of the Borel function f is needed here. Between
A events, the already accumulated contribution to B_h(T) is constant.
Changing the lower endpoint of the remaining Poisson interval changes
its bounded expectation by at most 2C lambda times that time change.
Equivalently the finite-count martingale representation is

 dD_s=(D_s^+-D_(s-))[dN_s-lambda ds].               (MDF3)

Its jumps and its continuous compensating drift are bounded, uniformly
in h, by constants depending only on C and lambda.

## MDF2. The tilted law has the same structural row class

The elementary finite-channel likelihood formula makes the A rate
under Q^f equal to

                 lambda D_s^+/D_(s-).              (MDF4)

Its mark law remains Gamma. The remaining physical categories retain
their actual predictable compensators: their compensated jumps have
zero covariation with the density martingale. In particular the new
physical row is the old remaining row plus MDF4 times Gamma.

Since c/C<=D_s^+/D_(s-)<=C/c, the new TOTAL row obeys

 (c/C)K_original<=K_tilted<=(C/c)K_original         (MDF5)

as kernels, including all marks. Original increment evenness survives.
These constants do not depend on h. This differs from tilting directly
by 1+B_h(T), whose upper ratio can depend on h.

The predictable covariance of D and V at an A event is zero: the
mark-independent density increment multiplies an even mean-zero mark.
Hence V remains a true martingale under Q^f. This also follows directly
from the even new row and the bounded-jump moments. Finite H6 moments,
the uniform spatial nonatomicity scope, and all ordinary null sets
are retained by the bounded equivalence of the full path laws.

Thus AES/WCP/PPA apply to each such tilted ACTUAL law with their own
stated hypotheses. If the original ordinary phase law has the whole
graph v=u(t,x), every Q^f law has that SAME graph. No future path is
independently restarted and no base strong-Markov assertion is used.

The same construction works for BCR's normalized multiplicative label:
replace the scalar rate and reset by 2lambda and (B+1/h)/2. The fixed
underlying law for that version is BCR's Q law. ASP is preferable when
one wants to keep the original row as the common reference.

## MDF3. Call potentials vary linearly before normalization

For a bounded signed function g, write

 M_s^g=E[g(B_h(T))|F_s].

For |epsilon| ||g||infinity<1, use f=1+epsilon g. Its unnormalized
call potential is

 U_epsilon(t,x)
   =E[(1+epsilon M_t^g)(x-X_t)_+]
   =U(t,x)+epsilon U_g(t,x),
 U_g(t,x)=E[M_t^g(x-X_t)_+].                        (MDF6)

Multiplying a probability call potential by its positive total mass
preserves convexity, so U_epsilon is convex in (t,x). Both M^g and
M^g V have zero predictable drift. The latter assertion uses the
mark-independent covariance cancellation checked above. Consequently
the distributional Hessian identity is

 D^2 U_g
   =E[M_t^g [[V_t^2,-V_t],[-V_t,1]] delta_(X_t)]dt. (MDF7)

On the whole ordinary graph, if
a_g(t,x)=E[M_t^g|X_t=x], this becomes

                     D^2 U_g=a_g D^2 U.             (MDF8)

The first derivatives are continuous: weighted cumulative measures
have the same nonatomicity modulus, and the bounded count martingale
has deterministic-time stochastic continuity. U_g is a difference
of C1 convex potentials, with locally bounded first derivatives.

MDF8 is a physical measure identity. It is NOT the false assertion
that grad U_g in the old physical Minty chart has derivative a_g DP.
CMS explicitly prevents that inference on the collapsed image.

## MDF4. Exact mixed Monge--Ampere coefficients retain both labels

Let an independent original copy carry M_t^{g'} (the prime denotes
the copy, not another function). WCP for Q^(1+epsilon g), followed
by the bounded likelihood change, gives

 MA[U+epsilon U_g]
  =(1/2)E sum_meetings (1+epsilon M_r^g)
                    (1+epsilon M_r^{g'}) |V_r-V'_r| delta_(r,X_r).
                                                               (MDF9)

The normalization Z_epsilon cancels: the call potential scales by
Z_epsilon, and its two-dimensional Monge--Ampere measure scales by
Z_epsilon^2. To justify the meeting likelihood, one may first use
the ordinary Gaussian tube: at each time its pair expectation is
reweighted by D_t D'_t. Bounded likelihoods and WCP's uniform clock
moments pass to the actual weighted meetings. The count martingales
are continuous at those meetings because A velocity jumps cannot
occur there.

In two dimensions the Hessian determinant distribution is quadratic
in the first derivatives. Smooth convex approximation, with uniform
gradient convergence, identifies it with the canonical Alexandrov
measure for each convex U_epsilon. Thus comparing the polynomial
coefficients in MDF9 is legitimate. If C_1 is the coefficient of
epsilon and C_2 that of epsilon^2, then

 C_1=(1/2)E sum (M_r^g+M_r^{g'})|V_r-V'_r|delta_(r,X_r),
 C_2=(1/2)E sum M_r^g M_r^{g'}|V_r-V'_r|delta_(r,X_r). (MDF10)

The usual bilinear mixed Monge--Ampere measure MA(U,U_g) is C_1/2.
C_2 is the weak determinant of U_g and may be signed; no convexity
of U_g alone is claimed. The bounded labels and WCP pay all total
variations on buffered compact regions. Two distinct terminal
functions give the corresponding polarized cross coefficient by
using 1+epsilon M^g+delta M^k.

These formulas give a concrete actual-label interpretation of the
mixed Hessian measures, retaining BOTH crossing histories. They do
not replace their product by ordinary conditional label means.

## MDF5. Why an ordinary PPA reapplication is not yet a tagged anchor

The positive likelihoods make both the ordinary base measures and
their actual pressure measures mutually absolutely continuous with
the reference ones, with bounded density ratios. After transfer from
the tilted rank coordinate to the same physical base, PPA says that
each regular-pressure pair has an endpoint v=u or v'=u. This is the
same velocity support property already true for the reference law.
Multiplying the pair measure by positive D D' does not by itself
extract the tag at that endpoint.

The desired stronger regular-pressure statement, in the notation of
TSL, would be

       integral T_* dlambda_y =sigma(y) E[T|ordinary base],    (MDF11)

where T_* is the tag of the endpoint whose velocity equals the
ordinary graph value. Neither the sum of endpoint tags in C_1 nor
their product in C_2 equals its right side automatically. In particular
the averaged-tag mass need not equal the ordinary tag mean times
the original pressure mass; TTC's posterior calibration forbids that
substitution. Even MDF11 would leave the other endpoint unanchored.

A proof using this family therefore needs a new justified locality
or factorization statement for the mixed Hessian measures on the
REGULAR pressure component, or another actual-source argument that
isolates the anchored endpoint. It must not invoke scalar Hessian
proportionality on the collapsed physical Minty image. At present
MDF9--10 provide exact data for that question, not its resolution.

## Supporting sources

- ASP, `current_additive_source_poisson_score.md`,
  `6f025da1e7d5bfcc529965bae51f471fc5e10d4e`.
- WCP, `rank_universal_weighted_crossing_pressure.md`,
  `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`.
- PPA, `rank_pressure_pair_anchor.md`, and the ordinary/null-set
  qualifications in its transfer back to actual pressure.
- CMS, `rank_common_minty_shear_countertest.md`, and direct TTC for
  the separate scalar-chart and averaged-tag obstructions.
- AES/HLS for the stochastic positive tagged-clock construction;
  the present likelihood family uses the additional count-only,
  mark-independent structure rather than an arbitrary history label.
