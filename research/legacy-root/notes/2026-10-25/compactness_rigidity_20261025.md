# One-dimensional rigidity from uniform velocity-fiber flatness

Version CR1, 25 October 2026. Author: `/root/compactness_rigidity`.
**Complete auxiliary candidate; not a proof of the target.** The missing full-target step is obtaining the uniform fiber flatness assumed below. No forward density or occupation estimate is used. This note preserves all kernel hypotheses of the target and adds a quantitative hypothesis on the solution, not on the kernel.

Write sigma=2s in (0,2). In this note d=1. Let f satisfy the target equation in the explicit local C1(t,x)/C2(v) classical domain used in the repository, with compact-continuous derivatives, bounded measurable exterior velocity values, and essential bounds

    M = ||f||_(L-infinity(D)),    H = ||h||_(L-infinity(Q)).

Let U=(1/4,1) times (-3/4,3/4). Assume, for every (t,x) in U,

\[
 \operatorname{osc}_{|v|<3/4} f(t,x,v)\le\varepsilon. \tag{CR1.1}
\]

Put g(t,x)=f(t,x,0). There is a constant C depending only on sigma and Lambda (and the fixed displayed geometry) such that for t,t' in (1/2,1), x,x' in (-1/2,1/2),

\[
 |g(t,x)-g(t',x')|
 \le C\varepsilon+C(M+H)(|t-t'|+|x-x'|).             \tag{CR1.2}
\]

Consequently, for arbitrary v,v' in (-3/4,3/4),

\[
 |f(t,x,v)-f(t',x',v')|
 \le C\varepsilon+C(M+H)(|t-t'|+|x-x'|).             \tag{CR1.3}
\]

The lower ellipticity bound is not needed for this implication. The dependence only on the upper bound is consistent with the statement: flatness itself is the strong additional input.

## CR2 — Essential norms give pointwise truncated inequalities

Fix m=1/8. For bases |v|<5/8, all v+w with |w|<m belong to the classical region |v+w|<3/4. Define

\[
 \mathcal P_m^+ f(t,x,v)
   =\frac\Lambda2\int_{|w|<m}
     (\delta_w^2f(t,x,v))_+\,|w|^{-1-\sigma}dw,
\]

\[
 \mathcal P_m^- f(t,x,v)
   =\frac\Lambda2\int_{|w|<m}
     (\delta_w^2f(t,x,v))_-\,|w|^{-1-\sigma}dw,
\]

where delta_w^2 f=f(v+w)+f(v-w)-2f(v) and a_- = max(-a,0). On compact subsets both expressions are continuous in (t,x,v): compact-continuous velocity Hessians dominate the small-increment integrands by C|w|^(1-sigma), while the remaining compact annulus uses continuity of f. Neither expression contains the original measurable coefficient.

For almost every (t,x), the essential strip bound gives |f(t,x,v')|<=M for almost every exterior v'. Interior continuity gives |f|<=M at every interior base. Therefore the part of Lf with |w|>=m has absolute value at most

\[
 C_{\sigma}\Lambda M m^{-\sigma}.                 \tag{CR2.1}
\]

Increment evenness, nonnegativity, and the upper bound imply, at almost every classical base,

\[
 -\mathcal P_m^-f-H-C_{\sigma}\Lambda M m^{-\sigma}
 \le Tf
 \le\mathcal P_m^+f+H+C_{\sigma}\Lambda M m^{-\sigma}.
                                                               \tag{CR2.2}
\]

All expressions in this last display are continuous except the already eliminated original kernel and source. Thus the inequalities extend from almost every base to every base in the open classical comparison region. This is why the envelope argument below retains essential source and solution norms; it does not evaluate an uncontrolled representative of h at a touching point.

## CR3 — Velocity envelopes and their first-order inequalities

Take r=1/8 and c in {-1/2,0,1/2}. Initially assume epsilon>0 and define, on U,

\[
 G_c(t,x)=\max_{|v-c|\le r}
 \left(f(t,x,v)-4\varepsilon\frac{|v-c|^2}{r^2}\right),
\]

\[
 F_c(t,x)=\min_{|v-c|\le r}
 \left(f(t,x,v)+4\varepsilon\frac{|v-c|^2}{r^2}\right).
                                                               \tag{CR3.1}
\]

The envelopes are continuous by compact maximization of a jointly continuous function. Every maximizing or minimizing velocity is within r/2 of c: comparison with v=c and (CR1.1) bounds the penalty by epsilon. In particular it is an interior velocity, and its r/2 neighborhood stays in the velocity ball defining the envelope. Moreover

\[
 |G_c-g|\le\varepsilon,\qquad |F_c-g|\le\varepsilon. \tag{CR3.2}
\]

Suppose a smooth phi touches G_c from above at (t,x), and let v_* maximize its defining expression. Then f-phi-4epsilon|v-c|^2/r^2 has a local maximum in (t,x,v) at (t,x,v_*). Its t,x derivatives agree with phi's. For |w|<r/2 its second velocity difference is at most 8epsilon |w|^2/r^2. For r/2<=|w|<m, its positive second difference is at most 2epsilon, by (CR1.1). Hence

\[
 \mathcal P_m^+f(t,x,v_*)
 \le C_\sigma\Lambda\varepsilon r^{-\sigma}.        \tag{CR3.3}
\]

Apply (CR2.2). Since |v_*-c|<=r/2<=r, one obtains the viscosity inequality

\[
 \partial_tG_c+c\partial_xG_c-r|\partial_xG_c|\le B,
 \qquad
 B=H+C_\sigma\Lambda(M+\varepsilon).                \tag{CR3.4}
\]

The fixed powers m^(-sigma), r^(-sigma) have been absorbed into C_sigma. The lower envelope similarly satisfies

\[
 \partial_tF_c+c\partial_xF_c+r|\partial_xF_c|\ge-B.
                                                               \tag{CR3.5}
\]

If epsilon=0, run the same proof with an arbitrary positive epsilon' in place of epsilon and send epsilon' to zero in the final estimates. If an upper bound epsilon>2M was supplied, replace it by min(epsilon,2M); (CR1.1) is still valid. Thus B may be bounded by C_sigma,Lambda (M+H). The case M=0 is immediate.

## CR4 — A calibrated-path lemma for the first-order envelopes

Let W be continuous on an open spacetime set and a viscosity subsolution of

\[
 W_t+cW_x-r|W_x|\le B.                              \tag{CR4.1}
\]

If the closed backward cone from (t,x) of duration Delta is compactly contained in that set, there is an absolutely continuous backward path gamma:[0,Delta]->R such that

\[
 \gamma(0)=x,\qquad
 -c-r\le\dot\gamma(q)\le-c+r\quad\text{a.e.},
\]

\[
 W(t,x)\le W(t-q,\gamma(q))+Bq
          \quad\text{for every }q\in[0,\Delta].     \tag{CR4.2}
\]

Here the backward cone is |y-(x-cq)|<=rq at elapsed time q. The same conclusion, with the value inequality reversed and -Bq, holds for a continuous viscosity supersolution of W_t+cW_x+r|W_x|>=-B.

For completeness the underlying cone comparison is

\[
 W(t,x)\le
 \max_{|y-(x-c\delta)|\le r\delta}W(t-\delta,y)+B\delta.
                                                               \tag{CR4.3}
\]

One direct proof is to remove c by translation and B by subtracting Bt. The resulting inequality is W_t-r|W_x|<=0. Let M_eta be the maximum of the bottom-time values on the slightly enlarged cone base of radius r delta+eta. On the cone, use the barrier

\[
 M_\eta+\kappa(\tau-(t-\delta))
   +\psi\bigl(|y-x|-r(t-\tau)\bigr),
\]

where psi is smooth, nondecreasing, zero up to eta/2, and bigger than twice the local oscillation by eta. Run this comparison on the ENLARGED cone |y-x|<=r(t-tau)+eta, not on the original cone. Its bottom section is exactly the radius r delta+eta used in M_eta, and its lateral boundary has psi argument eta. Thus the barrier dominates both the initial and lateral boundaries of this enlarged cone. Where psi varies, the barrier has time derivative minus r times the absolute space derivative equal to kappa>0. It is smooth at y=x because psi is flat there. The viscosity maximum principle (or a positive term tending to infinity at a slightly later terminal time, followed by its vanishing limit) excludes a positive interior excess. Send kappa and eta to zero. This proves (CR4.3) using only the displayed first-order inequality.

Apply (CR4.3) on an n-step equal partition of [0,Delta]. Recursively choose a point at the preceding time realizing its compact maximum. The polygonal interpolant has slope in [-c-r,-c+r], and the telescoped value inequality holds at every grid time. The interpolants are equi-Lipschitz and confined to the closed cone. A uniformly convergent subsequence exists. Uniform continuity of W on that compact cone passes the grid inequalities to every elapsed time q and gives (CR4.2). Apply the argument to -W for the supersolution version. Thus a single path works at every prefix time; an endpoint-only choice has not been used at the crossing below.

## CR5 — Crossing paths give the spatial estimate

First take t in (1/2,1), x<y in (-5/8,5/8), and h=y-x<=1/16. Set

\[
 a=1/2,\qquad \Delta=\frac{h}{2(a-r)}=\frac43h.
\]

By CR4, take a backward path from (t,y) calibrated for the upper envelope G_a, and another from (t,x) calibrated for the lower envelope F_(-a). Denote them gamma_y and gamma_x. The first has slope at most -(a-r), and the second at least a-r. Therefore

\[
 \gamma_y(q)-\gamma_x(q)\le h-2(a-r)q.
\]

The difference starts positive and is nonpositive at q=Delta. By continuity the paths meet at some q_*<=Delta. All paths used are inside U: Delta<=1/12, their past times are at least 5/12>1/4, and their displacement from either endpoint is at most (a+r)Delta<=5/96<1/8. The slightly enlarged cones required in CR4 also fit, by strict interior margins.

At the meeting point, (CR3.2) bounds G_a-F_(-a) by 2epsilon. The two prefix inequalities in CR4 now give

\[
 g(t,y)-g(t,x)
 \le4\varepsilon+2Bq_*
 \le4\varepsilon+\frac{B}{a-r}|y-x|.               \tag{CR5.1}
\]

Reverse the roles of upper/lower envelopes and their velocity centers to obtain the opposite difference. For |y-x|>1/16, the elementary bound 2M<=32M|y-x| suffices. Consequently

\[
 |g(t,y)-g(t,x)|\le4\varepsilon+C(M+H)|y-x|
                                                               \tag{CR5.2}
\]

on (1/2,1) times (-5/8,5/8), with a structural C.

The fact that the calibrated paths meet uses one spatial dimension in an essential way. Merely drawing two transverse cones in higher dimensions would not justify this step.

## CR6 — Time estimate and compactness consequence

Let t,t+h belong to (1/2,1), x in (-1/2,1/2), and 0<h<=1/16. Apply CR4 to G_0 and F_0 from (t+h,x) backward to time t. Their endpoints lie within rh of x and hence within (-5/8,5/8). By (CR3.2), the two calibrated inequalities, and (CR5.2),

\[
 |g(t+h,x)-g(t,x)|
 \le6\varepsilon+C(M+H)h.                          \tag{CR6.1}
\]

For h>1/16 use 2M<=32Mh. The triangle inequality combines CR5.2 and CR6.1 into CR1.2; CR3.2 or the initial flatness assumption then gives CR1.3.

In particular, a sequence with uniformly bounded M_n+H_n and epsilon_n->0 is precompact locally in the interior in the uniform norm after discarding finitely many terms for each prescribed tolerance. Indeed (CR1.2) supplies an asymptotic common modulus in (t,x), and (CR1.1) supplies uniform convergence to velocity-independent profiles. A diagonal Arzela-Ascoli argument gives a subsequential limit. Every limit is locally Lipschitz in (t,x) with a structural bound and independent of v. This conclusion follows from the quantitative crossing argument, not just from distinct upper/lower half-relaxed limits.

## Exact remaining full-target obligation

The target supplies no estimate making the supremum over (t,x) of the entire velocity-fiber oscillation small. A small weighted martingale/collision dissipation is not this uniform flatness norm. Obtaining such a norm, or a replacement sufficient at the crossing point, remains unproved. In particular CR1 does not supply a contraction for arbitrary bounded solutions: the error is C epsilon, not theta epsilon with theta<1. No generic bootstrap based solely on this estimate closes the target.
