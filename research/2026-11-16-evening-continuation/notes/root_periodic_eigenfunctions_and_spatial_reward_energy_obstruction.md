# Periodic full-row eigenfunctions and an exact spatial-reward energy obstruction

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: PSE26, version 2.
Status: CHECKED auxiliary construction; independent scoped audit below.
Version 1 is preserved at blob 83c07be720af45f2feb7d071c259871e969546e1.
Version 2 corrects only the t=0 transport-derivative wording and records
the review; the mathematical formulas and conclusions are unchanged.

For each fixed `0<sigma<2`, this note constructs ONE fixed ellipticity
interval and smooth bounded ORIGINAL even rows whose bounded global
eigenfunctions have unbounded local H^(sigma/2) energy. A common-focus
lift then gives actual backward harmonic fields of a later SPATIAL
terminal reward with divergent literal product receiving energy,
despite vanishing one-color fidelity error and ordinary/count-weighted
future work. The original law, its true product marks, the spatial
reward and all future jumps are the same objects in this construction.

This is NOT a counterexample to the requested Holder theorem. It also
does NOT identify these original-law harmonic fields with NLA's
natural-ground harmonic fields, or supply the native two-color coarse
face. Those distinctions are retained in Section 9.

## 1. Normalization and a periodic baseline with no zero increment mass

Fix d=3 and sigma in (0,2). Use the normalized stable measure

    nu_sigma(dw)=c_(3,sigma)|w|^(-3-sigma)dw,

so the constant row 1 has Fourier symbol -|xi|^sigma. This fixed
positive normalization can be absorbed into the target's lambda and
Lambda. Write L_q for the original even full generator, in the
paired convention

    L_q u(y)=(1/2)int q(y,w) delta_w^2 u(y) nu_sigma(dw).

All periodic functions below are extended to R^3, with period 2pi in
each coordinate. Set v_*=(0,0,2pi/3), z=y+v_*, and

    u0(y)=2[cos z1 cos z2+cos z1 cos z3+cos z2 cos z3],
    gamma=2^(sigma/2).

The six distinct cosine frequencies are e_i+e_j and e_i-e_j,
1<=i<j<=3, all of length sqrt(2). Consequently

    L_1 u0=-gamma u0,
    u0(0)=0,
    D^2u0(0)=H=diag(-1,-1,2).                         (PSE1)

The first derivative at zero need not vanish and is retained below.
Define

    S0(y)=int |delta_w^2 u0(y)| nu_sigma(dw).

Then

    min_(y in T^3) S0(y)>0.                           (PSE2)

Indeed S0 is continuous by the uniform quadratic small-mark bound
and bounded full tails. If it vanished, every coefficient
cos((e_i+/-e_j).z) would be zero, since the six cosine functions of
w and the constant function are linearly independent. The two
conditions cos(zi+zj)=cos(zi-zj)=0 imply that one of zi,zj is an
integer multiple of pi and the other is pi/2 modulo pi. This
cannot hold for all three pairs of coordinates: a triangle cannot
be assigned two opposite types on each edge. Thus S0 never vanishes,
and compactness proves PSE2.

At y=0 its signed integral is zero by PSE1 and its absolute integral
is positive. Hence there are two fixed bounded mark sets of positive
measure, away from w=0 and from the period lattice, on which
delta_w^2 u0(0) has opposite signs bounded away from zero. One may
also choose sufficiently small fixed annular cones directly from H.
These sets will supply a coarse signed margin near the nodal point.

## 2. One fixed amplification template and a small periodic patch

Use exactly the finite template input of LRE26 v1 Section 2: the
Le--Sun--Tran Lemma 3.1 template on Q=(-1/2,1/2)^3, with child
scale rho=kappa/sqrt(c), child volume fraction at least phi>0,
compact collars, and amplification -c. The constants kappa and phi
are fixed there. Choose c ONCE large enough that

    D=c rho^(2-sigma)>1,
    c rho>1,
    G=phi c^2 rho^(4-sigma)>1.                          (PSE3)

The external input is only this finite smooth geometric template;
no local PDE conclusion is imported. All later constants may depend
on this one choice of c, hence the resulting contrast can be large.

Permuting coordinates and reversing the sign gives the same template
for M=diag(-1,-1,1). Let B=diag(1,1,sqrt(2)), so B^T M B=H.
Choose a small physical patch scale r>0, fixed before N grows. The
root parallelepiped is r B^(-1)Q. A fixed larger ball of radius Cr
contains it and its cutoff collars; C is structural.

Let Q2(y)=u0(0)+Du0(0).y+(1/2)y.Hy be the second Taylor polynomial.
A smooth periodic cutoff, equal to one on a neighborhood of the
root and supported in a fixed larger ball of radius Cr, defines

    u0^r(y)=u0(y)+chi_r(y)[Q2(y)-u0(y)].

The flattening error E_r=u0^r-u0 satisfies

    ||D^j E_r||_infinity<=C_j r^(3-j),  j=0,1,2,3,

and is supported in that ball. In a still larger fixed multiple
of r, the Hessian of u0^r differs from H by O(r), so it remains
uniformly indefinite when r is small. Within the root it is
exactly the quadratic Q2, with its affine term unchanged.

Insert the rescaled fixed template recursively in the root and its
children, exactly as in LRE6, using initial Hessian M rather than
M/2 and the fixed linear map B. Let F_k^r be the generation-k
perturbation, periodically extended. Its supports are disjoint
at a fixed generation, and

    ||D^j F_k^r||_infinity
       <=C_j r^(2-j)c^k rho^((2-j)k),  j=0,1,2,3.

Put

    u_N=u0^r+sum_(k=0)^(N-1) F_k^r.                     (PSE4)

Since c rho^2=kappa^2<1, these are bounded by one fixed K and

    ||u_N-u0||_infinity<=C r^2.                         (PSE5)

They are smooth and periodic at every finite N, with individual
derivative bounds but no uniform derivative assertion. Outside
the fixed patch support they equal u0 exactly.

## 3. Uniform signed full-increment margins

Write

    D_N(y,w)=delta_w^2 u_N(y),
    A_N(y)=int D_N(y,w) nu_sigma(dw),
    S_N(y)=int |D_N(y,w)| nu_sigma(dw).

We claim that r can be chosen once, and a fixed constant a_ref>1
can be chosen once, so that for some omega,s_*>0 independent of N,

    S_N(y)>=s_*,
    |A_N(y)+2gamma u_N(y)/a_ref|
                        <=(1-omega)S_N(y)              (PSE6)

for every y in R^3. The proof keeps every large and receiving mark.

First consider y in a fixed larger patch ball. If k is the last
open active generation at y, use the exact last-generation collar
argument of LRE Sections 3--4. The fixed anisotropic change of
coordinates changes only constants in the stable integrals and
the cone angles. Positive and negative fine increment masses are
each at least

    c r^(2-sigma) D^k,

and their complete absolute mass is at most

    C[1+r^(2-sigma)D^k].

At points outside all active cubes, use k=-1 and the fixed-scale
indefinite Hessian. At the last finite generation there are no
future terms. Boundary points use the preceding open generation.
Future perturbations are bounded by their summable amplitudes
outside the fixed child collars, not by their derivative norms.
Periodically repeated patches are covered by the same global
amplitude bound and are farther away than these collars.

There is also an independent lower bound c0>0 for EACH signed mass
throughout the larger patch. On the two fixed mark sets following
PSE2, both endpoints stay outside the shrinking patch when r is
small. The perturbation of their second difference is at most
C r^2 at the sender, while continuity of the baseline in y costs
O(r). Both fixed signs therefore persist. Combining this with the
fine cones gives

    int (D_N)_+ nu, int (D_N)_- nu
       >=c[1+r^(2-sigma)D^k],
    S_N<=C[1+r^(2-sigma)D^k].                           (PSE7)

For y outside active cubes the same statement holds with bounded
scale factor; the flattening error costs at most C r^(3-sigma).
Consequently `|A_N|<=(1-omega0)S_N` throughout this patch, with
omega0 independent of r sufficiently small and of N. Also
`|u_N(y)|<=Cr` there, because the baseline vanishes at its center.
Shrinking r pays the extra `2gamma u_N/a_ref` in PSE6.

Outside a sufficiently large multiple of the patch radius, every
perturbation is separated from y by at least a fixed multiple of r,
unless y is in another identical period cell, where the same proof
applies. The full stable tail and PSE5 give

    |A_N-A_base|+|S_N-S0|<=C r^(2-sigma),
    u_N=u0,
    A_base=-2gamma u0.                                (PSE8)

This estimate includes all period copies: the global amplitude
bound is sufficient after excluding the r-ball. Set, for example,
a_ref=2. The baseline expression in PSE6 is then A_base/2 and
has absolute value at most S0/2. PSE2 and sigma<2 allow r to be
chosen so that PSE8 preserves a strict fraction of this margin.
Together with PSE7 this proves PSE6 globally. The choices of patch
radii can have overlapping annuli, so no intervening region is
omitted.

## 4. A global smooth positive original row with the exact eigenvalue

Use the fixed even cutoff weight

    h(w)=|w|^2/(1+|w|^2),   H_sigma=int h(w)nu_sigma(dw)<infinity.

For b>0 put

    B_(N,b)(y)=int D_N(y,w)
                    tanh[D_N(y,w)/(b h(w))]nu_sigma(dw).

The elementary inequality

    0<=|z|-z tanh(z/a)<=C a,  a>0,

gives the UNIFORM approximation

    0<=S_N-B_(N,b)<=C b H_sigma.                       (PSE9)

Choose one b>0 using omega and s_* so that
`B_(N,b)>=(1-omega/2)S_N` for all N,y. Define

    C_N(y)=[A_N(y)+2gamma u_N(y)/a_ref]/B_(N,b)(y),
    theta_*=(1-omega)/(1-omega/2)<1,
    q_N(y,w)=a_ref{1-C_N(y)tanh[D_N(y,w)/(b h(w))]}.
                                                               (PSE10)

Then

    a_ref(1-theta_*)<=q_N<=a_ref(1+theta_*),
    q_N(y,w)=q_N(y,-w),
    L_(q_N)u_N=-gamma u_N  on ALL of R^3.              (PSE11)

The last identity is exact, since the paired integral is
`(a_ref/2)(A_N-C_N B_(N,b))`. It is not a small-forcing statement.
All row bounds are independent of N.

At every fixed N, the functions A_N and B_(N,b) are smooth and
periodic in y. Differentiated paired increments are O_N(|w|^2)
near zero and bounded at infinity; this justifies differentiation
under the full integral. The positive denominator is bounded
below globally. The row is smooth in phase and for w!=0; its
scaled small-mark derivatives are bounded at each finite stage.
No smoothness at the excluded point w=0 or uniform derivative
bound in N is claimed. Large-mark phase derivatives are bounded
and their full stable intensity is finite, which suffices for
the ordinary smooth-stage process construction.

## 5. Unbounded local energy at this single fixed contrast

On every generation-N active parallelepiped the profile is a
quadratic with Hessian given by c^N times a fixed invertible
indefinite matrix, plus an arbitrary affine function. In centered
coordinates the mixed quadratic/affine contribution to its squared
fractional seminorm integrates to zero under simultaneous reflection
of the two points. The remaining quadratic integral is strictly
positive and finite for sigma<2.

Scaling and summing the generation-N cells, whose total volume
is at least a fixed multiple of r^3 phi^N, gives

    int_(patch) int_(patch)
       |u_N(y')-u_N(y)|^2/|y'-y|^(3+sigma) dy' dy
                     >=c r^(7-sigma)G^N.               (PSE12)

Only pairs in the same active cell are needed for this lower
bound. Other pairs are nonnegative and retained. In particular
the local H^(sigma/2) norms diverge at fixed sigma, fixed patch,
fixed lambda/Lambda and uniformly bounded global eigenfunctions.

## 6. Exact solutions in the original kinetic PDE class

For the forward sign of the target equation, let

    f_N(t,x,v)=exp[-gamma t^(1+sigma)/(1+sigma)]u_N(x-tv),
    q_N^f(t,x,v,w)=q_N(x-tv,tw),  0<t<=1.              (PSE13)

The focal transport cancels. Changing physical mark from w to tw
in the full stable integral gives

    (partial_t+v.grad_x)f_N=L_(q_N^f) f_N,

with zero source. The original row is even and obeys PSE11's
fixed bounds at every point. At t=0 define the row arbitrarily
within those bounds; f_N is independent of v there and its transport
derivative matches the zero collision term. The bounded classical
solutions are global in phase; restriction to the target cylinder
is therefore legitimate.

For t in a fixed compact subinterval of (1/2,1), and x in a
sufficiently small fixed ball, the active patch in x-tv lies
inside a fixed interior velocity ball. A change of variables
and PSE12 show divergent local velocity energy, also after
integration in t and such x. Thus an ellipticity-only full
velocity-energy estimate would be stronger than the target
and is false even for homogeneous classical equations.

This does not defeat every positive Holder exponent. The
amplitudes and scales of the fixed template are compatible
with a small positive exponent depending on its contrast.

## 7. An actual backward harmonic field of a spatial terminal reward

Fix a terminal time T>0 and write tau=T-t. Define the ORIGINAL
kinetic row

    q_N^b(t,x,v,w)=q_N(x+tau v,tau w),  t<T.           (PSE14)

The row at t=T is immaterial to the law and can be assigned any
admissible value. Every row is original-even, with the same fixed
bounds. At a finite N its phase derivatives and scaled small-mark
derivatives are bounded on the fixed time interval. Standard
small-jump radial inversion plus the full finite large-jump
perturbation, as in the original part of NLA4, constructs the
actual conservative smooth-stage kinetic process. Time dependence
may be treated measurably; no derivative at t=T is needed.

Choose a_N=G^(-N/4) and K>=sup_N||u_N||_infinity. The spatial
terminal reward and its explicit field are

    phi_N(x)=a_N[K+u_N(x)]/(2K),
    U_N(t,x,v)=a_N/2
       +a_N exp[-gamma tau^(1+sigma)/(1+sigma)]
                                  u_N(x+tau v)/(2K). (PSE15)

They lie in [0,a_N]. Direct substitution using PSE11 gives

    (partial_t+A_N)U_N=0,
    U_N(T,x,v)=phi_N(x),
    U_N(t,z)=E_(t,z) phi_N(X_T).                        (PSE16)

The last equality follows from the bounded classical martingale
identity on the ACTUAL row PSE14. This is a genuinely spatial
terminal payoff, not a velocity payoff or a reference continuation.

Fix any source strip [t0,t1] with tau>=Delta>0. For any fixed
R<infinity and any positive smooth Student density eta, whose
minimum on compact velocity sets is positive, PSE12 implies

    inf_(t in [t0,t1], |x|<=R)
       int eta(v) Gamma_(q_N^b)U_N(t,x,v)dv
                           >=c_(R,Delta) G^(N/2).     (PSE17)

Indeed the receiving change y=x+tau v places the same fixed
active patch in a compact velocity set depending only on R
and Delta. Both ends of every retained cell pair stay there;
eta has a positive minimum, q>=lambda, and tau ranges over
a fixed positive compact interval. The lower bound is uniform
over the actual parent's compact spatial locations.

## 8. Genuine product marks and vanishing actual future work

Take, for specificity,

    eta(v)=c_eta <v>^(-2(3+sigma)),
    a(v)=a_* <v>^(-3-sigma),

with a_*>0 small and FIXED. The elementary inequality
`|u-v|<=2<v><u>` shows

    a(v)eta(u)du <= lambda nu_sigma(d(u-v)).

Therefore `J(v,du)=a(v)eta(u)du` is a genuine marked product
component of EVERY actual row PSE14. Its incoming rate is
bounded and is positive on every fixed velocity compact.
The marked clock is not declared constant; its compensator
is `int a(V_t)dt`. Marking it changes no physical row.

Start the actual process from X=0 and V distributed according
to eta, and let C_t count these subsequent genuine product
marks. Original evenness and the stable upper bound give
uniform sub-sigma velocity maximal tails, and X is the time
integral of V. Hence some fixed R has

    inf_N P(sup_(0<=t<=T)(|X_t|+|V_t|)<=R)>0.

On this event the actual source rate is bounded below. Thus
the source strip has uniformly positive true parent mass in
|X|<=R. By PSE17 its complete literal receiving-energy trace
diverges. No parent law is replaced by a product spatial law.

On the other hand take the immutable bit I=0. Since
0<=U_N<=a_N, every ordinary, receiving and count-weighted
absolute fidelity error tends to zero. The exact bounded
harmonic square formula gives

    E int_0^T Gamma_(q_N^b)U_N(t,Z_t)dt<=a_N^2.        (PSE18)

For the count-times-square identity the true marked jump
contributes its receiving U_N^2. Its sign is nonnegative, so

    E int_0^T C_(t-) Gamma_(q_N^b)U_N(t,Z_t)dt
                         <=a_N^2 E C_T<=C_T a_N^2.    (PSE19)

Indeed the drift of U_N vanishes, and the product formula is
the sum of this bracket and the actual marked receiving square.
The terminal count version follows from
`E[C_T|F_t]<=C_t+a_max(T-t)`. All physical tails and all later
marked and unmarked jumps remain in the same law.

Thus even exact fixed-gap harmonicity of a spatial terminal
reward on the ORIGINAL law does not give a universal fresh
receiving-energy bound from one-color fidelity and future work.

## 9. Precise boundary of this result

The target is an interior Holder assertion, with some positive
exponent allowed to depend on each fixed tuple. PSE12--19 do not
contradict it. In particular PSE13 only disproves a stronger
full-order velocity-energy estimate.

The natural generator in NLA is
`A^g F=g^-1 A_q(gF)-F g^-1 L_qg`. A field harmonic for the
original A_q is generally NOT harmonic for A^g; its additional
cross term must be retained. Neither bounded change-of-law
weights nor a small supremum corrector transfer an unbounded
receiving-energy conclusion. PSE15 is therefore not relabeled
as NLA's field. The separate natural eigenfunction construction
tests a different interface and must not be combined by name
alone.

This construction also has only one color. It does not supply
two native colors with a positive coarse risk, the prescribed
near-bit provenance, or a prescribed later time-integrated
spatial reward. A complete native counterexample or a target
counterexample would need all those missing premises in the
same actual construction, with the target's quantifiers.

## Sources and requested audit

- LRE26 v1, `challenge_laminate_full_tail_receiving_energy_and_forcing_gap.md`,
  blob `b236402da3c40756ede72334e86e9a4ebb00fbf1`, and its root
  audit `01df9704dee97d8ecea2e4b08bfe13b4a780c4b7`: finite template,
  last-generation collars, full future-amplitude tails and cell energy.
- Le--Sun--Tran arXiv:2608.13380v1, Lemma 3.1: only the finite
  smooth amplification template. The primary author-uploaded
  text and arXiv record were independently inspected by root.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`:
  original smooth-stage jump construction and exact marking
  conventions. No natural harmonicity is imported from it.

The periodic baseline, global target-matching selector, exact
original spatial-terminal lift and genuine marked-source
calibration are derived here. Audit should focus on PSE6's
global margins, the patch annulus, full periodic tails, the
sign/time scaling in PSE13--16, and the count identity with
a STATE-DEPENDENT bounded genuine source rate.

Independent audit of v1 modulo that explicit wording correction:
`../audits/challenge_audit_periodic_eigenfunctions_spatial_reward_energy.md`,
blob `54f935fef714a628ec1db3fbe9ab2ed270f499c9`. The review reports
no gap within the exact original-law auxiliary scope.
