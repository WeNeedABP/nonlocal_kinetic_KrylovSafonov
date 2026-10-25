# Actual contact paths and ordered one-dimensional fans

Version CPO1, 25 October 2026. Author: `/root/compactness_rigidity`.
**Complete auxiliary candidate; review requested.** This retains contact
structure that is discarded by the cone relaxation in SEB. It does not obtain
uniform density bounds and does not settle the target.

Use the normalization, region U, receiving interval J, parameters r,c,eta,
constant B and deficit D_eta^+ of `stopped_envelope_budget_20261025.md`, frozen
`df807fc3550f1fe471bfbae48bd6997704fdee10`. Write

\[
 \kappa=\frac{r^2}{8\eta},\qquad
 \widehat G_c(t,x)=\max_{v\in\overline J}
     \left\{f(t,x,v)-\frac{(v-c)^2}{2\kappa}\right\}.
                                                               \tag{CPO1.1}
\]

The closed velocity interval may be taken slightly inside the original
classical region; here closureJ=[-3/4,3/4] is compactly contained in|v|<1.
Whenever widehatG_c>1-eta, all its maximizers lie in|v-c|<r/2. It therefore
agrees with SEB's restricted envelope G_c at every high point. The GLOBAL
maximization in CPO1.1 is important: it permits cross-comparison of maximizing
velocities for two different center parameters.

Denote the nonempty compact maximizing set by A_c(t,x). On high points it is
interior in J and has an upper-semicontinuous graph, by continuity and compact
maximization.

## CPO2 — Euler construction using actual maximizing velocities

At any high point and ANY v in A_c(t,x), SEB2's contact calculation gives the
pointwise inequality

\[
 f_t(t,x,v)+v f_x(t,x,v)\le B-D_\eta^+(t,x).         \tag{CPO2.1}
\]

This does not require a spacetime test touching G: the velocity maximum alone
bounds the positive centered differences. Essential norms are already handled
by SEB2.3's continuous coefficient-free inequality.

Suppose widehatG_c(t_*,x_*)>=1-delta with0<=delta<eta. Choose a horizon T with
its closed cone compactly contained in U and

\[
 BT<\frac{\eta-\delta}{2}.                         \tag{CPO2.2}
\]

For each fine equal time mesh, start at(t_*,x_*) and, at the current high point,
select ANY maximizing velocity v_j. Make the backward Euler step

    (t_j,x_j) -> (t_j-h,x_j-h v_j).

The competitor v_j at the next point gives

\[
 \widehat G_c(t_j-h,x_j-hv_j)
 \ge \widehat G_c(t_j,x_j)
       +h(D_\eta^+(t_j,x_j)-B)-h\omega_f(h),        \tag{CPO2.3}
\]

where omega_f(h)->0 uniformly on the fixed compact cone and velocity interval.
This is the first-order Taylor remainder for the C1 t,x function f, evaluated
at a fixed v_j. It is uniform because its relevant derivatives are compactly
continuous. The quadratic velocity penalty is unchanged by the step.

Since D_eta^+>=0, iteration and CPO2.2 keep all the mesh points strictly above
1-eta for every sufficiently fine mesh. Thus the contact localization needed
at each step is maintained; it has not been assumed after the first step.
Polygonal interpolation gives uniformly Lipschitz paths. A uniformly convergent
subsequence yields gamma:[0,T]->R satisfying

\[
 \widehat G_c(t_*,x_*)
 \le\widehat G_c(t_*-q,\gamma(q))+Bq
      -\int_0^qD_\eta^+(t_*-a,\gamma(a))da
      \quad(0\le q\le T),                         \tag{CPO2.4}
\]

and remaining in the high region. The Riemann sums pass to the integral because
D_eta^+ is continuous on the compact cone; the Taylor remainders sum to at most
T omega_f(h), which tends to zero. Prefix times follow by uniform continuity.

Crucially, the limiting path also satisfies the contact inclusion

\[
 -\dot\gamma(q)\in
      \operatorname{conv} A_c(t_*-q,\gamma(q))
      \quad\text{for almost every }q.             \tag{CPO2.5}
\]

To verify this without an unjustified pointwise limit of velocities, use upper
semicontinuity of A_c on the compact high region. On a small time interval
around a differentiability point of gamma, the selected velocities on all
sufficiently fine Euler paths lie in an arbitrarily small neighborhood of the
contact sets at nearby states, hence of A_c at the limiting state. Their
averages lie near its convex hull. Pass first to the path limit and then shrink
the time interval. The derivative of gamma is the limit of these averaged
increments and belongs to that closed convex hull. This is also the standard
elementary separation proof for Euler limits of a compact upper-semicontinuous
differential inclusion.

No uniform bound on omega_f is asserted. It is needed only to establish actual
contact paths for each fixed classical solution; it does not enter B.

## CPO3 — Strict ordering of contact velocities in the center parameter

At a common high spacetime point, let c1<c2 and choose vi in A_ci. Applying the
two maximizing inequalities to the cross competitors v2 and v1 and adding gives

\[
 (c_2-c_1)(v_2-v_1)\ge0.                          \tag{CPO3.1}
\]

Both contacts are interior, so their first velocity derivatives satisfy

\[
 c_i=v_i-\kappa f_v(t,x,v_i).                       \tag{CPO3.2}
\]

They cannot have v1=v2. If K_f bounds |f_vv| on the relevant compact set, then

\[
 v_2-v_1\ge\frac{c_2-c_1}{1+\kappa K_f}>0.        \tag{CPO3.3}
\]

Thus every contact velocity at the first center is below every contact
velocity at the second. The same ordering holds for their convex hulls. This
is a stronger structural fact than merely placing each velocity in its own
uncertainty cone, but its quantitative separation currently depends on f.

## CPO4 — The ordering survives nearby spatial points

Let omega_x be a uniform modulus of continuity of f_v in x, uniformly in the
compact t,v region under consideration. At the same time t, suppose x1,x2 are
high points for c1<c2, respectively. Choose vi in A_ci(t,xi), and put
Delta_c=c2-c1. If

\[
 \kappa\,\omega_x(|x_1-x_2|)\le\Delta_c/2,         \tag{CPO4.1}
\]

then

\[
 v_2-v_1\ge\frac{\Delta_c}{2(1+\kappa K_f)}=:m_f>0.
                                                               \tag{CPO4.2}
\]

For the proof first rule out v2<v1. The two global maximizing inequalities,
now at their two spatial points, imply

\[
 \int_{v_1}^{v_2}
   [f_v(t,x_2,w)-f_v(t,x_1,w)]dw
       \ge -(v_2-v_1)\Delta_c/\kappa.              \tag{CPO4.3}
\]

If v2-v1<0, division by that negative number would require the average bracket
to be at most-Delta_c/kappa, contradicting CPO4.1. Equality v2=v1 is excluded
by the two stationary equations CPO3.2 and the same modulus bound. Now v2>v1;
subtract those stationary equations and use the velocity Hessian bound plus
omega_x to get

    Delta_c <= (1+kappa K_f)(v2-v1)+kappa omega_x(|x1-x2|).

This proves CPO4.2. No mixed derivative f_vx has been assumed. Compact-continuity
of f_v is enough for omega_x.

## CPO5 — Ordered calibrated fans; the present quantitative limit

Suppose every center c in a compact interval I of[-1/2,1/2] has
widehatG_c(t_*,x_*)>=1-delta, and choose a common T satisfying the cone geometry
and CPO2.2. Choose one path from CPO2 for each c. Then for c1<c2,

\[
 \gamma_{c_1}(q)>\gamma_{c_2}(q)
                 \quad\text{for every }q\in(0,T]. \tag{CPO5.1}
\]

Indeed, choose zeta_f>0 such that kappa omega_x(zeta_f)<=Delta_c/2. Whenever
the two positions differ by at most zeta_f, CPO4 applies to EVERY pair of contact
velocities and hence to their convex hulls. The difference
R(q)=gamma_c1(q)-gamma_c2(q) therefore satisfies R'(q)>=m_f almost everywhere
on{|R|<=zeta_f}. It starts at zero. The elementary one-dimensional differential
inequality prevents a return to zero and, more explicitly, gives

\[
 R(q)\ge\min(m_f q,\zeta_f).                       \tag{CPO5.2}
\]

This proof covers any contact-inclusion paths staying high; no favorable but
unjustified selection at a putative crossing is needed.

For each positive q the endpoint map c->gamma_c(q) is strictly decreasing. For the normalized uniform-center measure statements below, assume additionally that |I|>0.
Choosing one path for each c produces a measurable path-valued fan: at every
rational q its evaluation is monotone in c, and rational evaluations generate
the Borel sigma-algebra of the continuous path space. In particular the
pushforward of uniform center measure has no atoms at positive q. This does
NOT imply a density or uniform integrability on arbitrary receiving sets.

For comparison only, if the additional mixed derivative bound
||f_vx||<=L_f is available on the compact set, then one may take
omega_x(z)<=L_f z. In that additional smooth scope, CPO5.2 yields

\[
 \gamma_{c_1}(q)-\gamma_{c_2}(q)
 \ge(c_2-c_1)
 \min\left\{\frac{q}{2(1+\kappa K_f)},
                    \frac{1}{2\kappa L_f}\right\}.\tag{CPO5.3}
\]

When L_f=0 the second term is interpreted as infinity. Let L_q denote the minimum displayed in CPO5.3. The inverse endpoint
map is then Lipschitz, so the normalized uniform-center pushforward has a density bounded
by 1/(|I| L_q). This is only a
solution-derivative-dependent density estimate; neither K_f nor L_f is bounded
by the target data. It supplies no uniform occupation estimate.

## Relation to the remaining proof problem

The exact transport of contact paths is ordered in its center parameter and
cannot be replaced indiscriminately by an arbitrary small spatial drift. The
new obstruction is quantitative compression of this ordered fan. Pointwise
large negative f_vv can make the contact map almost flat; the nonlocal contact
gap may charge such compression at finite scales. A useful next lemma would
bound the inverse-fan distortion using the SEB collision budget, independently
of K_f and the spatial modulus omega_x. The current argument does not do this.

The finite-scale convex-dual calculation shared with the kinetic-ABP worker is:
if a Legendre contact map has slope image of diameter ell over a slope-parameter
interval of length L, then at its middle contacts its gap is at least
(L/8)|w| for2ell<=|w|<=r. The corresponding singular collision cost is at least
c lambda L integral_(2ell)^r w^(-sigma)dw. This diverges as ell->0 for sigma>=1,
but it is a contact-map statement, not yet a spatial-fan distortion theorem.
Its full hypotheses and proof belong to the separate kinetic-ABP contact note;
it is not used to establish any claim in CPO1--CPO5.
