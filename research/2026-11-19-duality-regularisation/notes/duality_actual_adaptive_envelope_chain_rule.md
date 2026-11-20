# Actual-law maximum gap for the adaptive posterior-normal envelope

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved conservative-law auxiliary theorem; independent audit
requested. The finite-max upper chain rule below keeps the original
predictable jump compensator. It assumes no moment of the initial law,
no regularity of an output-dependent normal field, and no uniqueness of
a changed feedback equation. It supplies a gap for a Gaussian-noisy
forecast posterior, not an exact-spatial-fiber theorem.

The instantaneous input is
`challenge_adaptive_normal_forecast_collision.md`, Git blob
`6131e5f1148e904ea850258aa46e565b4fc030ab` (ANC below). Its independent
audits include
`../audits/duality_audit_adaptive_normal_collision.md`, blob
`d4a7ea1ae46cd616d6b212aa8180050e7789133f`, and the root audit.
The same-history approximation mechanism is reconstructed here from
`duality_actual_history_forecast_chain_rule.md`, blob
`bb632972dbebb263347657c1781e4b8b36f2831e`.
The geometric consequence is recorded separately in
`root_directional_deficit_and_posterior_spread.md`, blob
`077a7a8085ac5b6ba6514fa86e40f015aefa9e65`.

## 1. Actual law, observation, and conclusion

Let `(X_t,V_t)` be an already specified conservative process on
`[0,T]`, with the exact characteristics

    X_t=X_0+int_0^t V_s ds,
    V_t=V_0+int_(|w|<=1)w(N-k_s(w)nu(dw)ds)
                    +int_(|w|>1)w N(ds,dw),
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2,
    lambda<=k_s(w)<=Lambda,
    k_s(w)=k_s(-w), predictable.                         (E1)

There is no additional continuous martingale or drift. The predictable
row can depend on the entire original history. Write
`mu_t=M Law(X_t,V_t)`, with any finite mass `M>0` and any initial
probability law. No position or velocity moment is required.

Fix `h,epsilon,m>0`, with `m epsilon^2<=1`, and `q=1+a in (1,2]`.
Use ANC's scalar Bessel kernel, weight W, point value F_delta, and
normalization C0. Choose its structural spatial blur `L=L(d,b,a)`.
For every Borel unit field eta(y), retain exactly

    f_(c,eta)(y,s)=int G_((Lh epsilon)^2 I_d)(y-X-cV)
                               phi_epsilon(s-eta(y).V)mu(dX,dV),
    g_(c,eta)=J_s f_(c,eta),
    F_(c,eta)(mu)=W int f_(c,eta)^q g_(c,eta)^(1-q),
    U_(c,eta)[mu]=W S_(c,eta)^*[q r^a-a J(r^q)], r=f/g. (E2)

The physical forecast parameter used in the functional is `|c|<=h`.
The same definition is also meaningful for other c when checking the
free-transport identity. Set

    F_c^star(mu)=sup_(Borel unit eta) F_(c,eta)(mu),
    omega(u)=(15/16)(1-u^2)^2 1_(|u|<=1),
    H(mu)=int omega(u) F_(hu)^star(mu)du,
    D(mu)=M F_delta-H(mu),
    P(mu)=-(1/h)int omega'(u)F_(hu)^star(mu)du.          (E3)

Then `H(mu_t)` is Lipschitz on finite time intervals at the fixed
observation scale, and for every `0<=s<=t<=T`,

    H(mu_t)-H(mu_s)
       <=int_s^t {P(mu_l)+epsilon^(-sigma)
                            [-nu_a C0 M+B_a D(mu_l)]}dl.       (E4)

Here `nu_a>0,B_a<infinity` are exactly constants supplied by ANC
(N6)--(N31). In particular there is no new regularity constant for
eta in (E4).

With `epsilon=h^(1/sigma)`, define

    z(t)=D(mu_t)/(M F_delta),
    eta_* =min{1/4,nu_a/(4B_a),nu_a^2/160}.             (E5)

Then

    z'(t)>=[nu_a-B_a z(t)-sqrt(10 z(t))]/h    a.e.,
    z(t)>=min{eta_*,z(s)+nu_a(t-s)/(2h)}               (E6)

for all `s<=t`. In particular the term `z(s)` can be replaced by
zero. The choice `q=2` is allowed. The constants in the resulting
positive gap depend only on `d,sigma,lambda,Lambda`, after fixing q=2;
they are uniform in m,h and the original prior subject to the stated
scale condition.

## 2. Continuity uniformly over arbitrary Borel normal fields

At every fixed output y, the scalar ratio obeys `0<r<=r0`, where
`r0=phi_epsilon(0)/(J phi_epsilon)(0)`. The perspective segment
formula on `0<=f<=r0 g` gives

    |F(f_1,g_1)-F(f_0,g_0)|
       <=W[q r0^a ||f_1-f_0||_1+a r0^q ||g_1-g_0||_1]. (E7)

There is a useful uniform version even though eta is only Borel.
Let the full Gaussian observation on `(y,v)` have density

    f_full,c(y,v)=int G_((Lh epsilon)^2)(y-X-cV)
                                      G_(epsilon^2 I_d)(v-V)dmu,
    g_full,c=J_d f_full,c,

where J_d is the isotropic d-dimensional Bessel probability kernel
with the same shape b and rate m. The measurable map
`(y,v)->(y,eta(y).v)` sends these two measures to the scalar numerator
and denominator in (E2). The second assertion follows because the
projection of J_d in any unit direction is exactly J, with the
direction held fixed at each y. Total variation contracts under this
same measurable map.

Consequently, if equal-mass positive priors `mu_n` converge narrowly
to mu, their full observed densities converge in L1, and therefore

    sup_(eta, |c|<=C) |F_(c,eta)(mu_n)-F_(c,eta)(mu)| ->0       (E8)

for every fixed finite C. The full observation depends continuously
on c and the prior in L1. This follows from the continuous bounded
Gaussian kernels, convergence on source compacts, tightness, and
preservation of mass. These same facts give joint continuity on any
compact family of priors and c's, making the convergence uniform on
such a family. No factor V is differentiated in this argument.

We also need continuity of the first-variation tests themselves,
uniformly over normal fields. For a fixed direction e, regard the
observed numerator and denominator as functions of `(c,y,s,e)`.
They converge locally uniformly when priors converge narrowly:
truncate the priors to a common source compact, use joint continuity
there, and control the remaining mass with the bounded kernels.
On a compact set of `(c,y,s,e)`, the denominator of the nonzero
limiting prior is bounded below by a positive constant. Indeed a
positive mass lies in a source compact and the Gaussian and smoothed
Bessel kernels have a positive minimum on the resulting compact.
Thus the ratios, and their powers a and q, converge locally uniformly
over this compact direction parameter. Substitution of `e=eta(y)`
preserves that uniform estimate.

In the beta part of U, move J onto the source observation kernel:
the scalar source kernel is then `k_epsilon=J phi_epsilon`.
Source derivatives differentiate only the Gaussian means, never eta.
For source z in a compact set and c in a compact interval, the
Gaussian kernels, k_epsilon, and their first two source derivatives
have integrable envelopes in `(y,s)`, uniformly over eta. For example
the scalar derivative envelope follows by convolving J with the
supremum over bounded translations of the corresponding Gaussian
derivative envelope. Truncate output space and use these envelopes
outside the truncation. It follows that

    U_(c,eta)[mu_n] -> U_(c,eta)[mu]
       locally uniformly in the original source, uniformly in eta,c,
       also with source derivatives through order two.         (E9)

Only compact intervals of c are used in (E9). All constants are
finite at the fixed scale; no uniform small-h derivative estimate is
asserted here.

## 3. Uniform bounds on the original jump tests

The bounded ratio and the Markov property of J give

    ||U_(c,eta)[mu]||_infinity<=W[q r0^a+a r0^q].        (E10)

For `|c|<=h`, the original source-velocity derivatives have coefficients
`c/(Lh epsilon)` and `eta(y)/epsilon`. Their Gaussian derivative L1
bounds and (E10) imply

    ||D_v^j U_(c,eta)[mu]||_infinity<=C_h, j=0,1,2,
    |delta_w^2 U_(c,eta)[mu](z)|
                                   <=C_h min{|w|^2,1}. (E11)

The constant is independent of the prior, eta, and c in the physical
forecast interval. In particular the full original paired generator
of every such test is absolutely bounded by a fixed C_h. All receiving
marks are included. The same bounds hold for a weighted average in c
of any measurable choice from a finite family of these tests.

## 4. Finite maxima and the exact free-group derivative

Fix a finite family of Borel unit fields `eta_1,...,eta_N`. Use the
SAME family at every c, and define

    E_(N,c)(mu)=max_(j<=N)F_(c,eta_j)(mu),
    H_N(mu)=int omega(u)E_(N,hu)(mu)du,
    D_N(mu)=M F_delta-H_N(mu),
    P_N(mu)=-(1/h)int omega'(u)E_(N,hu)(mu)du.           (E12)

These are bounded, and the first two are convex and positively
homogeneous. The uniform continuity proved above applies to E_N,H_N,
D_N,P_N with a modulus independent of N on a fixed compact family.

For `Phi_t(X,V)=(X+tV,V)`, the observation identity holds for EVERY
fixed eta:

    F_(c,eta)((Phi_t)#mu)=F_(c+t,eta)(mu).

It therefore holds after the finite maximum. Changing variables in
the forecast average gives the exact derivative

    (d/dt)H_N((Phi_t)#mu)=P_N((Phi_t)#mu).              (E13)

This is differentiation of the bounded c-function against the smooth
compact weight. It does not differentiate the maximizing index, eta,
or a prior velocity moment. The derivative is continuous in t and
narrowly continuous in the prior, by (E8).

Since `int omega'=0`, `0<=M F_delta-E_(N,c)<=M F_delta`, and
`int omega'^2/omega=10`, weighted Cauchy gives

    |P_N(mu)|<=sqrt(10 M F_delta D_N(mu))/h.            (E14)

The same identity and bound hold for the full supremum in (E3),
either directly by (E8), or by the limit in Section 7.

## 5. The finite-jump upper chain rule, without active-gradient uniqueness

For `0<r<1`, keep precisely the original marks larger than r:

    V_t^r=V_0+int_0^t int_(|w|>r)w N(ds,dw),
    X_t^r=X_0+int_0^t V_s^r ds,
    mu_t^r=M Law(X_t^r,V_t^r),
    nu_t^r=(Phi_(-t))#mu_t^r.                          (E15)

The compensator is the original `k_s(w)`, with its full original
history. It is not evaluated on the truncated path. The free-frame
law has a weak finite signed source R_s^r satisfying

    nu_t^r-nu_s^r=int_s^t R_l^r dl,
    |R_l^r|(phase)<=2M Lambda nu(|w|>r).                (E16)

The equality is a weak measure identity. In particular this curve has
TV-Lipschitz increments, but no total-variation-norm derivative is
assumed. A retained mark changes the free-frame point by `(-lw,w)`.

We prove an upper chain rule by time partitions. Set
`G_l^N(nu)=H_N((Phi_l)#nu)`. On a partition interval `[l_0,l_1]`, split
the functional change into a state change at fixed time l_1 and the
explicit time change with the earlier free-frame law held fixed.
For each c, choose the smallest index `j(c)` maximizing the slice at
the ENDPOINT physical law `mu_(l_1)^r`. This choice is measurable in
c, since the finitely many slice values are continuous in c. Then

    E_(N,c)(mu_(l_1)^r)-E_(N,c)((Phi_(l_1))#nu_(l_0)^r)
       <=F_(c,eta_j(c))(mu_(l_1)^r)
                     -F_(c,eta_j(c))((Phi_(l_1))#nu_(l_0)^r).   (E17)

For each fixed selected index the right side is its EXACT positive
segment first-variation formula. With the two physical priors denoted
by mu_1 and mu_0, respectively, that formula is

    F_(c,eta)(mu_1)-F_(c,eta)(mu_0)
       =int_0^1 <U_(c,eta)[(1-theta)mu_0+theta mu_1],
                                                  mu_1-mu_0>dtheta. (E18)

The ratio bounds dominate its derivative. Integrate (E17)--(E18)
against the forecast weight and insert the weak source (E16), after
pulling each test back by Phi_(l_1). These tests are bounded continuous
functions of the free-frame source, even when eta is only Borel:
all source dependence is smoothed by the Gaussian kernels.

As the partition mesh tends to zero, the segment priors and times
converge uniformly narrowly to the current ones. Equation (E9) is
uniform over the selected fields, so the pulled-back tests converge
locally uniformly to their current-time versions, with the SAME
selected index. Tightness of the finite measure
`|R_l^r|(dz)dl`, together with (E10), handles the complement of a
source compact. Thus replacing the segment tests by current tests
produces an error tending to zero. This argument does not assert
convergence or uniqueness of the selected active indices.

At an intermediate time l, the index active at l_1 has slice deficit
at most the current finite-max slice deficit plus an error tending
uniformly to zero:

    M F_delta-F_(c,eta_j(c))(mu_l^r)
       <=M F_delta-E_(N,c)(mu_l^r)+o(1).               (E19)

Indeed its value equals the maximum at l_1, and both individual
values and their finite maximum have the common uniform continuity
modulus (E8). This is the only use of activity in the collision
estimate; no derivative of a maximizer is required.

Under Phi_l a free-frame jump `(-lw,w)` becomes exactly `(0,w)`.
Evenness therefore pairs the resulting current tests into the original
velocity second differences. ANC's pointwise estimate (N6) applies
for every selected field, source point, and actual predictable row.
The finite-jump process omits `|w|<=r`; restoring these marks only for
the estimate costs at most `C_h M Lambda r^(2-sigma)` by (E11).
It does not replace the path law. Integrating (E19) in c shows that
the state increments are bounded above, in the partition limit, by

    int_s^t {epsilon^(-sigma)[-nu_a C0 M+B_a D_N(mu_l^r)]
                              +C_h M Lambda r^(2-sigma)}dl.    (E20)

The explicit time increments are handled by (E13). Their derivatives
are bounded and uniformly narrowly continuous on the compact family
of laws and times in use, so the partition sums converge to
`int_s^t P_N(mu_l^r)dl`. Combining with (E20) proves the finite-jump
version of (E4).

For later compactness, this same partition argument yields a uniform
two-sided Lipschitz bound for `H_N(mu_l^r)`. For the lower inequality
choose an active index at the BEGINNING of each interval, reverse
(E17), and use (E18). No coercive estimate is needed for this bound:
the absolute full paired-generator bound in (E11) controls both
choices by C_h M, independently of r,N. Together with the uniform
bound on P_N, this proves

    |H_N(mu_t^r)-H_N(mu_s^r)|<=C_h M |t-s|.            (E21)

The constant can depend on the fixed observation scale and structural
parameters. This assertion does not use a rate of continuity of an
active index or a Banach-space derivative of the measure law.

## 6. Return to the actual full-jump law

Evenness cancels the compensation on every bounded symmetric annulus.
Thus the omitted small-jump difference is a square-integrable martingale:

    E sup_(l<=T)|V_l-V_l^r|^2
       <=4 Lambda T |S^(d-1)|r^(2-sigma)/(2-sigma),
    sup_(l<=T)|X_l-X_l^r|
       <=T sup_(l<=T)|V_l-V_l^r|.                     (E22)

These are estimates of path DIFFERENCES, requiring no moment of their
common initial phase point. They imply narrow convergence of mu_l^r
to the actual mu_l, uniformly in l for a bounded-Lipschitz metric.
The finite-time actual path marginals form a tight family: cadlag
paths are bounded on compact time intervals almost surely. The same
is true for the approximating family by (E22).

Use (E8) on this compact family to pass the endpoints, D_N, and P_N
to the actual law in (E20). The omitted-core error tends to zero.
The bound (E21) passes as well. We obtain for every finite N

    H_N(mu_t)-H_N(mu_s)
       <=int_s^t {P_N(mu_l)+epsilon^(-sigma)
                            [-nu_a C0 M+B_a D_N(mu_l)]}dl,     (E23)

with a Lipschitz bound independent of N. The actual row has never
been changed. Since ANC holds source by source for every admissible
row, dependence of k on history rather than solely present phase
causes no additional conditioning or feedback assumption.

## 7. Passage from finite maxima to all measurable normals

There is a countable class of Borel unit fields sufficient for the
supremum at every fixed prior and c. Take unit directions from one
countable dense subset of the sphere; assign them to finite partitions
by rational boxes in a bounded region, and use a fixed unit direction
outside. Enumerate all such fields as `eta_1,eta_2,...`.

To justify sufficiency, fix a Borel eta and the forecast marginal
`rho_c(y)dy`. Finite Borel partitions can be approximated in this
finite measure by finite unions of rational boxes, and the directions
can be approximated by the dense subset. A sequence from the class
therefore converges to eta almost everywhere for this marginal,
after taking a subsequence. For each such y and each original V,
the scalar Gaussian with mean `eta_n(y).V` converges in L1 to the
one with mean `eta(y).V`. Its TV difference is at most two.
Dominated convergence against the joint forecast posterior gives
L1 convergence of the scalar numerator. J contracts the denominator
difference, and (E7) gives convergence of the functionals. No moment
of V enters this approximation.

Hence, with the first N fields as the finite family,

    E_(N,c)(mu) increases to F_c^star(mu)               (E24)

for every fixed prior and c. Bounded monotone convergence gives
`H_N->H`, `D_N->D`; bounded dominated convergence gives `P_N->P`,
including their time integrals in (E23). The uniform Lipschitz bound
(E21) shows that H along the actual law is Lipschitz as well.
Passing N to infinity proves (E4). This countable construction also
proves all needed measurability of the envelope; an uncountable
Danskin theorem or a measurable active gradient is unnecessary.

## 8. Quantitative comparison and geometric scope

The Cauchy bound (E14) passes to the supremum. Since
`C0/F_delta>=1`, differentiation of (E4) with
`epsilon^(-sigma)=1/h` gives the first inequality in (E6).
When `0<=z<=eta_*`, the two adverse terms obey

    B_a z<=nu_a/4, sqrt(10z)<=nu_a/4.

Thus `z'>=nu_a/(2h)` almost everywhere on this sublevel. The usual
absolutely continuous barrier comparison gives the second inequality
in (E6): z reaches eta_* at the stated rate and cannot subsequently
cross below it. This is valid also when the initial law is singular
or has arbitrary tails.

Combined with the independently recorded directional point-deficit
lemma, the result implies a structural positive fraction of noisy
forecast posterior states with truncated velocity spread at scale
epsilon in EVERY direction and about EVERY scalar center. That
conversion concerns original V; it is not a variance created solely
by the added scalar observation noise.

The result remains an auxiliary actual-law theorem. It neither
constructs every Borel martingale law nor changes its characteristics.
Killed or injected laws require their actual signed source ledger.
Most importantly, the posterior conditions on a spatial Gaussian of
width `Lh epsilon` and averages forecast times `|c|<=h`. An exact-X
conditional hyperplane exclusion, a negative determinant moment, or
the target Euclidean Holder estimate needs an additional argument.
