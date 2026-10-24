# Stationary one-dimensional Hölder estimate at arbitrary contrast

Version ST1, 2026-10-24. **Complete candidate; independent review pending.**
This is a restricted theorem: spatial dimension one and solutions independent
of physical time. The kernel may depend measurably on both phase variables and
on the entire jump increment, with no radial factorization or small contrast.
It does not settle the time-dependent target.

Write `sigma=2s` and let `M^-`, `M^+` be the increment-even velocity extremals
with bounds `lambda |w|^(-1-sigma)` and `Lambda |w|^(-1-sigma)`. Their convention
is `L_k u=(1/2) integral delta_w^2 u k(x,v,w)|w|^(-1-sigma)dw`.

## ST1 — Precise restricted theorem

Let `0<sigma<2` and `0<lambda<=Lambda`. Suppose `f` is bounded on
`(-1,1)_x x R_v`, is continuously differentiable in x and twice continuously
differentiable in v locally in `(-1,1)^2`, with these derivatives continuous,
and satisfies, almost everywhere in that square,
\[
 \mathcal M^-f-H\le v f_x\le\mathcal M^+f+H,
 \qquad H\ge0.                                      \tag{ST1.1}
\]
Then some `beta in (0,min(1,sigma))` and C, depending only on
`sigma,lambda,Lambda`, satisfy
\[
 |f(x,v)-f(y,w)|\le C(M+H)
       (|v-w|+|x-y|^{1/(1+\sigma)})^\beta,
 \quad (x,v),(y,w)\in(-1/2,1/2)^2,                  \tag{ST1.2}
\]
where `M=ess sup |f|` on the full strip. In particular f has Euclidean
Hölder exponent `beta/(1+sigma)` there. A stationary solution of the stated
linear equation satisfies (ST1.1) with `H=||h|| infinity`. Even if its kernel
and source retain a physical-time parameter, Fubini gives (ST1.1) from the
almost-everywhere equation, since f itself is stationary.

First clip f on the whole strip to `[-M,M]`. Interior continuity shows that
this changes no interior value. Fubini shows that it changes the collision
integrals only for a null set of x, so (ST1.1) remains valid almost everywhere.
Thus all global bounds below are pointwise. The case `M+H=0` is immediate.

The proof has two different scalings. At zero velocity it uses stationary
kinetic scaling. At nonzero velocity it uses x as a signed parabolic time.
No velocity translation is claimed to preserve stationarity.

## ST2 — A controlled crossing inside a fixed interior square

Put `D=(-1/2,1/2)^2`. There exists a fixed `rho in (0,1/8)` such that, from
every point of
\[
 C_\rho=(-\rho^{1+\sigma},\rho^{1+\sigma})\times(-\rho,\rho),
\]
every process with generator `A=-v partial_x+L_k`, where the coefficient is
lambda for `|w|<=zeta` and lies in `[lambda,Lambda]` elsewhere, has an event
E with probability at least `p_E>0` on which:

* the path stays in D for `0<=t<=1`;
* its continuous x-coordinate passes from below `-rho^(1+sigma)` to above
  `rho^(1+sigma)`;
* `|X'_t|=|V_t|<=1/2` almost everywhere.

The constants are uniform in all measurable coefficients and sufficiently
small zeta. Here and below such kernels are extended by lambda outside the
comparison domain. Their processes are constructed by additive lambda-stable
noise and finitely many state-dependent acceptances of independent residual
Poisson proposals on `|w|>zeta`. This is a literal finite interlacing
construction, not an existence assumption for an arbitrary rough SDE.

For an explicit crossing skeleton set `u=1/8`. Prescribe one velocity jump
near `+u` at time `1/8` and a second near `-3u` at time `1/2`. Starting at
zero, the first segment has velocity u and the last segment velocity -2u;
thus `X_(3/8)=-u/4` and `X_1=5u/8`. The skeleton stays strictly inside D.
Choose rho so that both the initial x- and v-errors are less than `u/100`.
Small fixed intervals about these two times and marks preserve all strict
inequalities, still with positive margins. All these choices depend only on
sigma and the fixed geometry.

Choose a smaller jump threshold r. On the independent upper-intensity
proposal process `Lambda 1_{|w|>r}|w|^(-1-sigma)dw dt`, require exactly those
two proposals, with their acceptance marks at most `lambda/Lambda`, and no
others before time one. This has fixed positive probability and both jumps
are accepted at every possible state. Conditional on its entire proposal
configuration, the small-jump driving measures remain independent. Their
accepted compensated sum is a martingale with
\[
 E\sup_{t\le1}|M_t^{\rm small}|^2\le C\Lambda r^{2-\sigma}.
\]
Evenness cancels the finite-annulus drift. The x-error is the time integral
of the velocity error. Choosing r small gives conditional probability at
least one half of remaining within the skeleton margins. This proves the
claim, uniformly for `zeta<r`. Conditioning on future *accepted* jumps is
not used.

## ST3 — Fixed-set hitting and stationary oscillation improvement

For every closed set `A subset closure(C_rho)`, let
`h_A(x)=|{v:(x,v) in A}|`, so `0<=h_A<=2rho`. The one-dimensional area
formula on E gives
\[
 \int_0^1 h_A(X_t)dt\ge 2|A|.                       \tag{ST3.1}
\]
Indeed X is absolutely continuous, crosses the entire spatial interval, and
has speed at most 1/2. Applying the chain rule to the Lipschitz primitive of
h_A proves the inequality without requiring monotonicity of X.

Let `tau=tau_A wedge tau_D wedge 1`, and let `P_A` be the probability of
hitting A by time one and before exiting D. If the starting point belongs to
A, the next conclusion is immediate. Otherwise removal of the part after
the first hit loses at most `2rho` on each hit path, while E has no exit.
Therefore
\[
 E\int_0^\tau h_A(X_t)dt\ge 2p_E|A|-2\rho P_A.
\]
Before tau, a jump to a velocity in the fiber of A has size less than one.
Its intensity is at least `lambda h_A(X_t)`. The number of jumps landing in
A up to tau is at most one and its expectation is at most P_A. The
compensator identity, first restricted to `epsilon<|w|<1/epsilon` and then
by monotone convergence, yields
\[
 P_A\ge\lambda E\int_0^\tau h_A(X_t)dt,
 \qquad
 P_A\ge c_H|A|,\quad
 c_H={2\lambda p_E\over1+2\rho\lambda}>0.          \tag{ST3.2}
\]
This is a hitting assertion for fixed phase-space sets at a variable time.
No density or fixed-terminal-time minorization is asserted.

Suppose now `|u|<=1` on `(-1,1)xR` and
`M^-u-epsilon<=v u_x<=M^+u+epsilon` almost everywhere in `C_1`.
One of the closed sets
\[
 A_- =\{u\le0\}\cap\overline C_\rho,
 \qquad A_+ =\{u\ge0\}\cap\overline C_\rho
\]
has at least half the measure of C_rho. Suppose it is A_-. Choose a smooth
velocity cutoff `0<=chi<=1`, equal to one on `[-1/2,1/2]`, supported in
`(-3/4,3/4)`, and set `G=chi(1-u)`. Thus G is nonnegative at every receiving
velocity. At comparison bases in D, for every admissible k,
`L_k G<=L_k(1-u)`. Consequently
\[
 vG_x-\mathcal M^-G\ge-\epsilon \quad\hbox{a.e. in }D.
                                                               \tag{ST3.3}
\]
The two terms on the left are continuous because G is compactly supported
in the velocity region where u is classical. The extremal integral is
continuous by a locally uniform second-difference bound near zero and
dominated convergence away from zero. Thus (ST3.3) holds everywhere.

Select its exact minimizing even kernel (lambda on positive second
differences, Lambda on negative ones) and replace it by lambda on
`|w|<=zeta`. The error on the compact comparison square is bounded by
`e_zeta=C_G zeta^(2-sigma)`, tending to zero for this fixed u. Hence the
actual cutoff process satisfies `A G<=epsilon+e_zeta` before exit from D.
One may also cut G off smoothly in x outside a neighborhood of closure(D)
to justify the bounded classical Dynkin test globally. This does not change
the test or its velocity generator before or at the stopping time.

Dynkin at tau, global nonnegativity of G, and G>=1 on A_- imply, for every
starting point z in C_rho,
\[
 1-u(z)=G(z)\ge P_{A_-}-(\epsilon+e_\zeta).
\]
Let zeta tend to zero. By (ST3.2), `P_A>=p_*:=c_H|C_rho|/2` for the chosen
half-measure set. If `epsilon<=epsilon_0:=p_*/2`, then `u<=1-p_*/2` on
C_rho. The case A_+ uses `G=chi(1+u)` and gives the corresponding lower
improvement. Therefore
\[
 \operatorname{osc}_{C_\rho}u\le2(1-\delta_*),
 \qquad \delta_*=p_*/4>0.                           \tag{ST3.4}
\]
The cutoff is removed separately for each fixed test before this lemma is
used in the iteration; all constants are independent of that cutoff.

## ST4 — Zero-velocity Hölder envelope, including the tails

For `C_r(x0)={|x-x0|<r^(1+sigma), |v|<r}`, stationary kinetic scaling is
\[
 (x,v)=(x_0+r^{1+\sigma}X,rV).
\]
Both sides of the equation acquire the same factor `r^sigma`. Ellipticity
and evenness are unchanged. Set `q=rho/2` and choose beta positive and small
enough that
\[
 \beta<\min(1,\sigma),\qquad q^\beta\ge1-\delta_*,
 \qquad C_\sigma\Lambda
 \left({q^{-\beta}\over\sigma-\beta}-{1\over\sigma}\right)
 \le\epsilon_0/2.                                 \tag{ST4.1}
\]
The last left side tends to zero with beta. The harmless constant
`C_sigma` can be chosen larger than `2^(sigma+3)`.

Here are the tail details of the oscillation induction. Normalize the global
bound to one and the source to at most epsilon_0/2. Construct nested
intervals `I_k=[m_k-a_k,m_k+a_k]`, `a_k=q^(k beta)`, containing u on
`C_(q^k)`, starting with `[-1,1]`. The rescaled function
\[
 u_k(X,V)={u(q^{k(1+\sigma)}X,q^kV)-m_k\over a_k}
\]
has source at most `(epsilon_0/2)q^(k(sigma-beta))`. Nesting gives, on the
whole receiving-velocity strip over `|X|<1`,
\[
 |u_k(X,V)|\le 2q^{-\beta}\max(1,|V|)^\beta-1.     \tag{ST4.2}
\]
For `1<|V|<q^-k`, choose j<k with `q^(j+1)<=q^k|V|<q^j`. The original
point lies in C_(q^j), and nesting gives `|u-m_k|<=2a_j-a_k`, proving
(ST4.2). For `q^k|V|>=1`, use `|u|<=1` and `|m_k|<=1-a_k`.

Clip u_k to [-1,1] at every velocity. It is unchanged on C_1. At bases
`|V|<1/2`, its collision change is bounded by
\[
 \Lambda 2^{1+\sigma}\int_{|V'|>1}
   2(q^{-\beta}|V'|^\beta-1)|V'|^{-1-\sigma}dV'
 \le\epsilon_0/2.                                 \tag{ST4.3}
\]
Thus the clipped function satisfies the required extremal inequalities with
error epsilon_0 in C_(1/2). Rescale that stationary box to C_1 and apply
(ST3.4). The source decreases further by `2^-sigma`. Its oscillation on
`C_(rho/2)=C_q` is at most `2(1-delta_*)<=2q^beta`, allowing the next nested
interval. This completes the induction.

Initial normalization and a fixed interior scaling now give constants R0>0
and C such that for every `|x0|<=3/4` and `0<r<=R0`,
\[
 \operatorname{osc}_{C_r(x_0)}f\le C(M+H)r^\beta.  \tag{ST4.4}
\]
In particular
\[
 |f(x,v)-f(x_0,0)|\le C(M+H)
   \max(|v|,|x-x_0|^{1/(1+\sigma)})^\beta          \tag{ST4.5}
\]
when the maximum is at most R0. Fixed larger radii are covered by the global
bound. This gives regularity at zero-velocity centers only; the next step is
needed for all pairs in ST1.

## ST5 — The nonzero-velocity parabolic interface

The external input is Chang Lara and Dávila, *Regularity for solutions of non
local parabolic equations*, arXiv:1109.3247v2 (16 May 2012), Theorem 5.1,
printed pp.26–27, with the class L0 defined in Section 2.3, printed p.5:
https://arxiv.org/pdf/1109.3247 . The actual theorem and kernel definition
were opened and read on 2026-10-24. It gives a structural parabolic Hölder
estimate for continuous functions satisfying both extremal inequalities with
bounded error in `B_2 x (-1,0]`. Its data are the local supremum, uniform
weighted L1 tail, and error; its metric is `|dy|+|dt|^(1/sigma)`. Its L0
uses all even measurable increment kernels between `(2-sigma)/L` and
`(2-sigma)L` times the stable density. Any fixed positive lower and upper
bounds here fit this class by increasing L; take `sigma_0=sigma/2`.
No continuity of the original coefficients is required by this extremal
statement. Compact classical tests below satisfy its continuity and weighted
tail hypotheses and its inequalities pointwise, hence also in viscosity sense.

Decrease beta in ST4 if necessary so that it is no larger than the exponent
alpha_0 supplied by this theorem for ellipticity bounds `lambda/2,2Lambda`.
All previous bounds remain valid after this decrease, with adjusted constants.

Fix `a=|v0|>0`, first sufficiently small, and put `r=a/16`. Define
\[
 x=x_0+v_0r^\sigma\tau,\qquad v=v_0+ry,
 \qquad
 F(\tau,y)={f(x,v)-f(x_0,0)\over (M+H)a^\beta}.
                                                               \tag{ST5.1}
\]
The sign of v0 reverses the x-orientation when v0<0. On `|tau|<2, |y|<4`,
v and v0 have the same sign and `v0/v` lies between 4/5 and 4/3. Thus the
transformed equation has positive ellipticity bounds contained in
`[lambda/2,2Lambda]`. More precisely its extremal inequalities are those of
\[
 F_\tau={v_0\over v}L_{\widetilde k}F+widetilde h,
 \qquad |\widetilde h|\le C a^{\sigma-\beta},       \tag{ST5.2}
\]
where the displayed equation is shorthand for the corresponding pair of
extremal inequalities if only (ST1.1) was given. The rescaled coefficient is
`k(x,v,rw)` and remains even with the original bounds before multiplication
by v0/v. The factor in the source is `r^sigma v0/v`, divided by the amplitude
in (ST5.1); there is no missing inverse power of a.

Choose a structural `a0>0` so small that the entire displayed x-strip is
inside `(-1,1)` for `|x0|<=1/2`, and its spatial width and velocity cutoff
region fit the range of (ST4.5). That estimate, followed by the global bound
for more distant receiving velocities, gives for all y and `|tau|<2`
\[
 |F(\tau,y)|\le C(1+|y|)^\beta,\qquad 0<a\le a_0.
                                                               \tag{ST5.3}
\]
For clarity, when `|v0+ry|<=R0` use (ST4.5) with
`|x-x0|^(1/(1+sigma))<=C a`. When the maximum leaves that range, the global
bound gives `C a^-beta`, which is at most `C(1+|y|)^beta` once
`|v0+ry|>=R0`. The x-range was chosen small enough that it cannot itself
cause this latter failure.

Take a smooth cutoff chi(y) equal to one on [-3,3], supported in (-4,4),
and set `G=chi F`. This is globally bounded by a structural constant and
continuous in tau with values in the weighted L1 space. At `|y|<2`, the
cutoff changes the collision term by at most
\[
 C\int_{|y'|>3}(1+|y'|)^\beta |y'-y|^{-1-\sigma}dy'\le C,
                                                               \tag{ST5.4}
\]
because beta<sigma. Its extremal inequalities with bounded error initially
hold almost everywhere. Since G is compactly supported in the classical
region, `G_tau` and both extremals are continuous, so they hold everywhere.
The checked parabolic theorem, time-translated within `(-2,2)` and restricted
to a fixed smaller interior rectangle, yields
\[
 |F(\tau,y)-F(\tau',y')|
 \le C(|y-y'|+|\tau-\tau'|^{1/\sigma})^{\alpha_0}
 \quad (|y|,|y'|,|\tau|,|\tau'|\le c_0),           \tag{ST5.5}
\]
for some structural c0>0. A single translate of the theorem suffices after
choosing c0 small. This cutoff is precisely what prevents an unbounded
global norm `a^-beta` from spoiling the small-amplitude estimate.

For `a>=a0`, choose instead one fixed small radius r1 with
`r1<a0/16` and `r1^sigma` sufficiently small for the fixed x margins.
Use the amplitude `M+H` rather than `(M+H)a^beta`. The same parabolic
argument, now with the original global bound and no small-amplitude claim,
gives a uniform local parabolic Hölder estimate. All constants may depend
on the already structural a0 and r1.

## ST6 — Pairwise patching and scope

Let `d=|v-w|+|x-y|^(1/(1+sigma))` and `a=max(|v|,|w|)` for two interior
points. For d above a fixed structural threshold use the global bound.
If `d>=c a` for a fixed small c>0 and d is small, both points lie in a
zero-velocity box centered at x, of radius at most `C_c d`. Formula (ST4.4)
gives `|f(x,v)-f(y,w)|<=C(M+H)d^beta`.

Otherwise `d<c a`. Take the point with velocity magnitude a as the center
in ST5. For c small enough the other point is in the output rectangle of
(ST5.5). The normalized parabolic distance is bounded by
\[
 {16|v-w|\over a}
 +\left({16^\sigma|x-y|\over a^{1+\sigma}}\right)^{1/\sigma}
 \le C\left({d\over a}+({d\over a})^{1+1/\sigma}\right)
 \le C d/a.
\]
When `a<=a0`, (ST5.5) therefore gives
\[
 |f(x,v)-f(y,w)|\le C(M+H)a^\beta(d/a)^{\alpha_0}
 \le C(M+H)d^\beta,
\]
because beta<=alpha_0 and d/a<1. When `a>=a0`, use the fixed-radius
parabolic estimate, shrinking the global small-distance threshold if needed;
it also implies the displayed beta bound. This proves ST1.2.

Every process comparison in ST2–ST3 is for a literal constant-small-jump
kernel and is removed by a test-dependent cutoff limit. All source and
supremum norms are essential norms, repaired before pointwise comparison.
The only external regularity input is the explicitly checked nondegenerate
parabolic theorem in ST5. The new coarea mechanism is intrinsically
one-dimensional and stationary: it handles fixed phase-space sets, and does
not supply the moving spacetime-set hitting needed by the original target.
