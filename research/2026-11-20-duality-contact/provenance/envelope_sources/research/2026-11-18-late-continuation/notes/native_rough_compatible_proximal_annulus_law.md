# A full stable source law for a nonsmooth compatible proximal envelope

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **RAP31**, version 2.
Status: proved under the explicit GLOBAL bounded-classical source
hypotheses below; independent audit requested. No overlap theorem,
native-box localization, or target resolution is asserted.

The finite-annulus route was independently reconstructed with
`/root/alternative` and discussed with `/root`. It supplies an actual
full stable center law without applying an unproved Dynkin formula
directly to the nonsmooth envelope. The continuous-generator limit
is the same interface as CPB v2 Section 3, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, and FPR Sections 5--6,
blob `7c1ff7b4ed5a69584c75f81e158f04698308def3`.
PJL31 v2 (`f1617115dd5b8abf30d52d03d140a15eb4926d56`) supplies
the scalar margin algebra; VPJ31 v1
(`cf2a1ab671e7e75bca96cd59217ec137a1c1a9c7`) identifies why its
lower-test statement alone was not an actual-law assertion.

## 1. Global assumptions and the exact conclusion

Fix a finite time interval [0,T], d>=1, 0<sigma<2, and
0<lambda<=Lambda. Assume h is nonnegative and bounded by M,
is C1 in t,x and C2 in v, and these first derivatives and its
velocity Hessian are jointly continuous and globally bounded.
Assume the GLOBAL pointwise original source inequality

`(partial_t+v.grad_x+L_k)h<=A-R`,
`lambda<=k(t,x,v,w)=k(t,x,v,-w)<=Lambda`,
`A>=0`, `R>=0` continuous.                              (RAP1)

The paired generator uses the factor 1/2 and
`nu(dw)=|w|^(-d-sigma)dw`. Put
`A_h(t,y,v)=int |delta_w^2 h(t,y,v)|nu(dw)`.
Under the stated global derivative bounds A_h is bounded and
continuous by dominated convergence.

Fix delta,b,epsilon>0 and a focus T_*. Define the compatible envelope

`U(t,x,c)=inf_(y,v)[h(t,y,v)
 +|x-y-(t-T_*)(c-v)|^2/(2delta)+b|c-v|^2]`.            (RAP2)

Let M(t,x,c) be its compact nonempty set of TRUE minimizing phases.
Write

`a_w(t,x,c)=delta_w^2 U(t,x,c)`,
`q_U=(Lambda+lambda)/2
 -(Lambda/2)a_w/sqrt(a_w^2+epsilon^2 r_0(w)^2)`,
`r_0(w)=min(|w|^2,1)`,
`ell(t,x,c)=min_(y,v in M(t,x,c))
                   [R(t,y,v)+(lambda/8)A_h(t,y,v)]`.    (RAP3)

There is a genuine kinetic center law with X'=C, the full predictable
velocity row q_U, and any prescribed compact initial distribution.
For every deterministic t<=T it obeys

`E U(t,X_t,C_t)
 +E int_0^t [ell(s,X_s,C_s)+(lambda/8)A_U(s,X_s,C_s)]ds
 <=E U(0,X_0,C_0)+(A+C_epsilon)t`,
`A_U=int |delta_w^2 U|nu`,
`C_epsilon=(Lambda epsilon/4) int r_0 nu`.              (RAP4)

The nonnegative A_U may be infinite at some phase points. RAP4
implies it is finite at almost every actual ordinary-time occupation.
No smoothness or uniqueness of a minimizing map is assumed.

A Borel choice of a true minimizer attaining ell therefore gives
an actual center-law budget for the original R and A_h at that
selected phase. The selected receiver path need not itself be a
kinetic process. No generator is assigned to it; RAP4 was proved
for its center-law cost before making that selection.

## 2. Continuity and free-flow differentiation

Since 0<=h<=M, one has 0<=U<=M. Every minimizer has penalty at
most M. In the fixed free-offset form

`H_(a,d)(t,x,c)=h(t,x-a-(t-T_*)d,c-d)
                         +|a|^2/(2delta)+b|d|^2`,

only uniformly bounded a,d are needed to attain the infimum.
Consequently U is globally Lipschitz in its center variables and
time, with a finite constant depending on the fixed classical
stage and penalty parameters. In particular it is continuous.
Its minimizing sets are locally compact and upper hemicontinuous.

Along any finite free-flight segment `x'=c`, c constant, U is
absolutely continuous. At almost every time its directional
derivative exists. At such a point, EVERY active H_(a,d) touches
U from above along that same time line, with equality. Both
one-sided comparisons imply equality of the directional derivatives:

`D_flow U=Th(t,Y,V)` for every `(Y,V) in M(t,x,c)`.      (RAP5)

This statement differentiates fixed smooth branches, not a selected
minimizing map. It is valid along the free flights even when their
centers lie on a nonunique contact set.

At every w nonzero, q_U is continuous in (t,x,c), is even in w,
and belongs to `[lambda/2,Lambda+lambda/2]`. No full A_U is needed
to define that row.

## 3. Genuine finite-annulus laws and the original-source comparison

For r>0 first use the FULL finite-annulus compound-Poisson row
`q_U 1_(|w|>r)`. There is no infinite-activity baseline at this
intermediate step. Constant upper-rate thinning gives its actual
piecewise free kinetic law. Evenness makes the finite inner-mark
compensation zero. Large marks are retained without a first-moment
assumption on their sizes.

At a free-flow differentiation point choose any true minimizer.
Its candidate gap G_w>=0 satisfies

`delta_w^2 h(t,Y,V)=a_w+G_w+G_-w`.                     (RAP6)

On |w|>r, the exact PJL comparison and scalar margin inequality
therefore give

`D_flow U+L_(qU,>r) U
 <=A-R(t,Y,V)-(lambda/4)A_U^(>r)
       -int_(|w|>r) k(t,Y,V,w)G_w nu
       +C_epsilon+C_h r^(2-sigma)`.                  (RAP7)

Here the only omitted term is the ORIGINAL smooth h generator
on |w|<=r. Its absolute value is at most C_h r^(2-sigma), uniformly
in all centers and all active contacts, by the global velocity
Hessian bound. The same bound applies to A_h's omitted inner part.
There is no estimate of a nonexistent envelope Hessian at a corner.

The positive reserve in RAP7 dominates
`(lambda/8)[A_U^(>r)+A_h^(>r)(t,Y,V)]` by RAP6 and k>=lambda.
After one more C_h r^(2-sigma) error it follows that

`D_flow U+L_(qU,>r)U
 <=A+C_epsilon+C_h r^(2-sigma)
            -(lambda/8)A_U^(>r)-ell(t,x,c)`.           (RAP8)

This holds for every active contact, hence for its minimum cost ell.
The constants C_h may depend on the fixed original classical
derivative bounds. They multiply a vanishing inner-radius error;
they are not claimed uniform in a simultaneous native limit.

The ordinary finite-jump chain rule now applies to the bounded,
free-flight absolutely continuous function U. It yields

`E U(t,Z_t^r)
 +E int_0^t [ell(s,Z_s^r)+(lambda/8)A_U^(>r)(s,Z_s^r)]ds
 <=E U(0,Z_0)+(A+C_epsilon+C_h r^(2-sigma))t`.           (RAP9)

There is no hidden assumption E|C|<infinity when sigma<=1. For
each fixed r, U has bounded jumps and the jump count has finite
expectation. RAP8 bounds the positive free-flight derivative by
a finite constant depending on r. The path identity and bounded U
then make its negative derivative integrable as well. Localization
followed by the nonnegative cost limit justifies the displayed
expectation.

## 4. The full stable law and its full source budget

The finite-annulus rows are uniformly bounded above. For each
fixed small mark cutoff a, their jump rates above a and brackets
below a are bounded by `C a^(-sigma)` and `C a^(2-sigma)`.
The usual stable maximal beta moment for 0<beta<min(1,sigma),
compact containment, and stopping-time increment estimates give
tightness of the velocity laws; X is their time integral. These
are the same upper-row estimates used in the continuous-generator
construction cited above. No lower bound on the DELETED inner
rows is used at this intermediate stage.

For every smooth compact phase test, the finite-annulus generator
differs uniformly from the full q_U generator by O(r^(2-sigma)).
The latter is continuous and bounded by dominated convergence.
Every tight subsequential limit consequently solves the full
continuous-generator martingale problem. Its velocity jump
compensator is exactly q_U nu dt, with no extra Brownian component;
the uniform small-mark bracket bound tends to zero with its cutoff.
It has no fixed deterministic-time jumps. This is the genuine
full stable center law asserted above, not a fixed censored law.

The function ell is nonnegative and lower semicontinuous. Indeed,
along converging centers, minimizing contacts for its definition
have a converging subsequence in a common compact. The limit is
a true minimizer, and continuity of R and A_h gives a limiting
cost at least the minimum at the limiting center.

For every fixed rho>0, A_U^(>rho) is continuous and bounded.
In RAP9 along r_n down to zero, first retain only this truncated
cost, using r_n<rho. A Skorokhod realization converges at almost
every physical time; Fatou pays ell, and bounded continuity pays
U at each deterministic time and the rho-truncated cost. Thus
the limit satisfies RAP4 with A_U^(>rho). Monotone convergence
as rho decreases to zero gives the COMPLETE A_U term in RAP4.
The original small-mark error has already vanished at this fixed
classical stage.

Finally the compact true minimizer sets and continuous receiver
cost admit a measurable minimizing choice (equivalently use nested
countable compact-ball selections of their Borel compact graphs).
This just expresses ell by one actual receiver; it changes neither
the center law nor the proof of its cost estimate.

## 5. Conditional passage, honest stops, and the paid full jump gaps

The same passage gives a supermartingale, not only deterministic-time
expectations. At each finite annulus, the finite-jump chain rule
gives its conditional source inequality between deterministic s<t.
Multiply it by a bounded nonnegative continuous cylinder function
of center states at finitely many deterministic times no later
than s. Along the same Skorokhod subsequence these multipliers
converge, because the limit has no fixed-time jumps. The bounded U
terms pass by dominated convergence, and the nonnegative cost terms
pass by precisely the truncated-cost/Fatou argument above.

Such cylinder functions determine the past sigma field. Monotone
class, followed by the right-continuity passage from rational times,
therefore shows that

`U(t,Z_t)+int_0^t [ell(s,Z_s)+(lambda/8)A_U(s,Z_s)]ds
                       -(A+C_epsilon)t`              (RAP10)

is a supermartingale in the usual augmented center filtration.
It is of class D on [0,T]: U is bounded, and its nonnegative
increasing cost is dominated by the terminal cost, which has finite
expectation by RAP4. Consequently for every bounded honest stopping
time tau<=T,

`E U(tau,Z_tau)
 +E int_0^tau [ell+(lambda/8)A_U](s,Z_s)ds
 <=E U(0,Z_0)+(A+C_epsilon)E tau`.                     (RAP11)

The actual receiving U at a jump exit is retained. This optional
stopping statement uses the GLOBAL source hypothesis RAP1; it does
not establish the separate native-box source localization.

Choose a Borel true minimizer attaining ell and use its predictable
sending value at Z_(t-). For every mark let G_w be the literal
same-penalty gap from PJL4. On ordinary-time occupation where A_U
is finite, pairing the nonnegative gaps gives

`int G_w nu <=[A_h(t,Y,V)+A_U(t,Z_(t-))]/2`.            (RAP12)

Indeed `G_w+G_-w=delta_w^2 h-delta_w^2 U>=0` and both absolute
second-difference integrals are finite there. Positive compensation
on the FULL actual q_U jump process therefore gives

`E sum_(s<=tau) G_(Delta C_s)
 <=(q_+/2) E int_0^tau (A_h+A_U)ds
 <=(4q_+/lambda)[E U(0,Z_0)+(A+C_epsilon)E tau]`,
`q_+=Lambda+lambda/2`.                                (RAP13)

This is a structural multiple of the SAME source budget, not an
additional freely spendable reserve. Every accepted original
candidate receiver has the exact value `h_receiver+Q=U_post+G_w`.
Using that identity for a selected receiving record still requires
its actual predictable acceptance rule and its own U_post estimate.

## 6. Precise gain and remaining obligations

RAP removes global proximal uniqueness from an actual FULL stable
source law under RAP1's GLOBAL bounded-classical hypotheses. It
does not merely rename the lower-test viscosity calculation as
Dynkin's formula: the formula was used only for finite-jump laws,
then its positive costs were passed to the exact law.

The envelope geometry still gives, at every selected true minimizer,

`|C-V|^2<=U/b`,
`|X-Y-(t-T_*)(C-V)|^2<=2delta U`.

The budget has no penalty-derivative cost, apart from the actual
entrance U and the fixed parameters in the construction. Nevertheless
two original deficits generally produce different q_U center laws.
No common center component, common true receiving image, or positive
phase-density floor follows from RAP4.

This note deliberately does not claim a passage through an original
FINITE source box or a global unbounded native barrier. Such an
application needs a uniform source-valid localization and a proved
limiting true-exit convention; a generic stopped-path continuity
assertion is not supplied here. FGP31's finite-grid policy already
has its separate honest local-source stopping construction. Neither
that policy nor this global theorem resolves the remaining native
communication or PES/CRV signed-history gate.

Version record: v1, blob
`c36219c1b3a1268f013533646b0dfad25025a5e7`, is preserved in
`../versions/native_rough_compatible_proximal_annulus_law_v1.md`.
Version 2 adds the conditional passage, class-D stopping statement,
and the full receiving-gap consequence, after the independent
reconstruction by `/root/alternative`.
