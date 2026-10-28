# Conditional covariance gives local label overlap through an elliptic adjoint equation

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new auxiliary candidate, independently auditable; the full target remains
unresolved. The substantive extra hypothesis is **uniform conditional moment
nondegeneracy on an open connected spacetime region**. A merely measurable
positive-determinant level set does not suffice for the argument.

Inputs: PSH (`projected_singular_velocity_hyperplane_20261027a.md`, blob
`cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`), PWI
(`projected_weighted_compensated_integrability_20261027a.md`, blob
`1d762b3b0f152ea96e8d4ef8a0125599f144223c`), and LSP
(`limiting_spatial_label_partition_20261027a.md`). This note addresses the
communication obligation which PSH5 leaves even after projected absolute
continuity. It does not restrict a differential identity to a singular carrier.

## CAO1. An abstract current lemma

Let Omega be a connected open subset of R^n, n>=2. Let mu_0 and mu_1 be
nonnegative locally finite measures, and let mu=mu_0+mu_1. Suppose mu_0 and mu_1
are mutually singular. Let A be a bounded Borel symmetric matrix and G a bounded
Borel vector field such that, mu-almost everywhere on Omega,

    kappa I <= A <= L I,                                      (CAO1.1)

where kappa>0, and suppose, as distributions on the OPEN set Omega,

    Div(A mu_i)=G mu_i,                 i=0,1.                 (CAO1.2)

Then one of mu_0,mu_1 is identically zero on Omega.

The same conclusion holds with locally bounded A,G and a positive local lower
ellipticity bound on each compact subregion; apply the proof locally and use
connectedness. No continuity of A or G is assumed.

The proof uses the classical driftless elliptic adjoint reverse Holder theorem
stated precisely in CAO3. All the reduction steps, including the bounded drift
removal and passage from measures, are proved below.

## CAO2. Exact bounded-drift removal by one extra coordinate

Taking one more divergence in (CAO1.2) yields

    partial_j partial_k(A_jk mu_i)
                    -partial_j(G_j mu_i)=0.                  (CAO2.1)

Here the coordinate z in R^n includes physical time in the kinetic application;
this is an elliptic equation in all z coordinates, not a parabolic assertion.

For a nonnegative smooth density u satisfying (CAO2.1), introduce y in (-1,1)
and define

    v(z,y)=exp(y)u(z),

    B(z,y) = [[ A(z),       -G(z)/2 ],
              [ -G(z)^T/2, c exp(-y)]].                       (CAO2.2)

If |G|<=B_0 and A>=kappa I, choose

    c >= e [1+B_0^2/(2 kappa)].

Young's inequality gives, for every (xi,s),

    (xi,s).B(xi,s)
       >=(kappa/2)|xi|^2+
                         [c/e-B_0^2/(2 kappa)]s^2.

Thus B is uniformly positive definite on the slab and is bounded above by a
constant depending only on kappa,L,B_0. Its double divergence is exactly

    Div Div(B v)
      =exp(y)[Div Div(Au)-div(Gu)]
                         +partial_y^2(cu)=0.                 (CAO2.3)

The off-diagonal factor 1/2 accounts for the two mixed derivatives. The last
term vanishes because B_(n+1,n+1)v=cu is independent of y. This avoids invoking
any separate theorem for adjoint equations with a drift.

## CAO3. The one external analytic input and its precise scope

We use this classical Fabes--Stroock theorem: if B is a smooth symmetric
uniformly elliptic N by N matrix and v>=0 solves
`partial_alpha partial_beta(B_alpha,beta v)=0`, then, for 2D contained in its
domain,

    (average_D v^[N/(N-1)])^[(N-1)/N] <= C average_D v.         (CAO3.1)

The constant depends only on N and the ellipticity bounds, not on coefficient
derivatives. Only this smooth-coefficient form is needed. Its extension to our
measures is proved in CAO4, rather than silently assumed.

Source check, performed 2026-10-28: the primary research paper by P. Jung and
K. Woo, *Fabes--Stroock approach to higher integrability of Green's functions
and ABP estimates with L_d drift*, arXiv:2408.16522v2 (12 October 2025), Section
1.1, equation (1.3), states exactly this same-ball estimate in general dimension;
the distributional adjoint convention is (4.16). It cites E. B. Fabes and
D. W. Stroock, Duke Math. J. 51 (1984), 997--1016,
DOI 10.1215/S0012-7094-84-05145-7. The original DOI could not be opened in the
available reader, so this source check does not claim to have read that original
article. The smooth form is sufficient here.

Primary source URLs:

- https://arxiv.org/html/2408.16522v2
- https://doi.org/10.1215/S0012-7094-84-05145-7

A second primary research paper, K. Astala and J. Jaaskelainen, *Homeomorphic
solutions to reduced Beltrami equations*, Ann. Acad. Sci. Fenn. Math. 34 (2009),
607--613, states the two-dimensional measurable-coefficient version explicitly
as Theorem 2.1 on printed page 612 and explains the positivity consequence.
This is corroboration, not the higher-dimensional input:
https://www.acadsci.fi/mathematica/Vol34/vol34pp607-613.pdf

For completeness, the elementary positivity implication is reconstructed here.
Any nonnegative locally integrable v satisfying (CAO3.1) on every interior ball
is either zero everywhere or positive almost everywhere on each connected
domain. Indeed, if its zero set E has positive measure, a density point supplies
a ball D with |D\E|/|D|<C^(-N). Holder and (CAO3.1) give

    integral_D v
       <= C (|D\E|/|D|)^(1/N) integral_D v,

so v vanishes on D. A zero ball can be enlarged by a fixed factor 1+delta>1:
choose delta so that the relative measure of the new shell is <C^(-N), and
repeat the same inequality while the double ball stays in the domain. Chaining
interior balls along any compact path propagates vanishing through the connected
domain. This proves the dichotomy without a pointwise adjoint Harnack claim.

## CAO4. Convolution preserves the exact current equation and ellipticity

Fix one nonnegative locally finite measure eta satisfying
`Div(A eta)=G eta` on Omega, with the bounds in CAO1. Let phi_epsilon be a
nonnegative smooth compactly supported approximate identity. In the interior
where convolution stays inside Omega, set

    u_epsilon = eta*phi_epsilon + epsilon,
    M_epsilon = (A eta)*phi_epsilon + epsilon I,
    H_epsilon = (G eta)*phi_epsilon,
    A_epsilon = M_epsilon/u_epsilon,
    G_epsilon = H_epsilon/u_epsilon.                           (CAO4.1)

Then u_epsilon>0 and all displayed quantities are smooth. Crucially,

    Div(A_epsilon u_epsilon)
                =H_epsilon=G_epsilon u_epsilon,               (CAO4.2)

and

    min(kappa,1) I <= A_epsilon <= max(L,1) I,
    |G_epsilon|<=||G||_infinity.                              (CAO4.3)

These statements follow by convolving the matrix inequalities relative to eta;
they do not require unweighted convolution of a merely measurable A to commute
with multiplication by eta. The added epsilon I has zero divergence.

Apply CAO2--CAO3 with N=n+1 to u_epsilon. On every ball D whose double 2D
is compactly contained in Omega x (-1,1), for epsilon sufficiently small the
lifted densities exp(y)u_epsilon have a uniform
L^[N/(N-1)] bound, because their L1 masses in D are uniformly bounded by local
finiteness of eta. Weak compactness and convergence as measures imply that

    exp(y) eta(dz)dy = v(z,y) dzdy

with an L^[N/(N-1)] density locally. Consequently eta=u(z)dz on Omega. Local
L1 continuity of convolution now gives u_epsilon -> u in L1 on compact sets.
Weak lower semicontinuity, together with convergence of the right-hand average,
passes (CAO3.1) to v=exp(y)u. Thus either eta=0 or u>0 almost everywhere on
connected Omega. Covering by compact interior balls handles unbounded domains.

Apply this dichotomy separately to eta=mu_0 and eta=mu_1. If both are nonzero,
both have positive densities almost everywhere in Omega, contradicting mutual
singularity. This proves CAO1. In this abstract proof even PWI is unnecessary:
the preserved-current mollification and adjoint estimate supply absolute
continuity directly. PWI supplies a stronger integrability exponent in its
kinetic setting, but that improvement is not needed for the overlap implication.

## CAO5. Apply the lemma to an actual conserved spatial color

Use the conservative LSP limiting law on (0,T), and write z=(t,x), n=d+1,
mu(dt,dx)=dt Law(X_t)(dx). Let I in {0,1} be its conserved initial label with

    I=chi(t,X_t) for dt tensor P-almost every (t,omega).

Let mu_i(dt,dx)=dt P(I=i,X_t in dx), so mu_i=1_{chi=i}mu. Put

    a(v)=(1,v),       w(v)=exp(-|v|^2),
    A(t,x)=E[w(V_t) a(V_t) tensor a(V_t) | t,X_t=x],
    G_j(t,x)=E[L_t(w a_j)(V_t) | t,X_t=x].                    (CAO5.1)

The expectation of the predictable generator can be disintegrated against
dt P; no Markov realization is required. All entries of A and all G_j are
bounded, by the bounded-test estimates in PSH2. Optional finite receiving
generators of uniformly bounded rate are harmless for these bounds.

Ito's formula, multiplied by the INITIAL filtration-measurable constant
1_{I=i}, gives the tagged current equation. Since the label is visible from
(t,x), conditioning its current and its true generator source yields

    M_i=A mu_i,                 Div M_i=G mu_i                 (CAO5.2)

on the whole open interior (0,T)xR^d. Initial and terminal measures live at
t=0,T and therefore do not occur on this open set. This calculation is for
the conservative population, not for an arbitrary killed process with an
interior endpoint measure, and not for a restriction to the singular part.

Therefore, on any connected open Omega contained in (0,T)xR^d where

    A>=kappa I     mu-almost everywhere for some kappa>0,       (CAO5.3)

the exact label chi is constant mu-almost everywhere. Equivalently, two
nontrivial spatial colors cannot both put positive occupation mass in such an
Omega. Since A has a structural upper bound, a uniform determinant lower bound
on Omega is an equivalent sufficient condition up to fixed powers/constants.

If (CAO5.3) holds locally throughout the connected full interior, then LSP's
two positive masses contradict CAO1. This is a conditional exclusion theorem.
Neither PSH, WVP, WGC nor the original stable lower bound currently supplies
this OPEN-region covariance premise for arbitrary Borel conditional fields.

## CAO6. Why positive determinant almost everywhere cannot replace the premise

The following smooth matrix-current example isolates the missing localization.
On Omega=(-1,1)^2 with coordinates (t,x), take

    mu=dt dx,       A(t,x)=diag(1,x^2),       G(t,x)=(0,2x),
    mu_+=1_{x>0}mu,                    mu_-=1_{x<0}mu.          (CAO6.1)

Then A is positive definite at mu-almost every point, and all quantities are
bounded and smooth except the two color densities. Nevertheless

    Div(A mu_+)=G mu_+,             Div(A mu_-)=G mu_-.         (CAO6.2)

The only candidate interface term is `x^2 delta_{x=0}`, which is zero. Thus two
mutually singular nonzero colors solve the SAME exact first-order current
system, even though the full occupation is absolutely continuous and its
matrix is positive definite almost everywhere. The degeneracy line separates
the two open regions of uniform local ellipticity.

This A is also an unweighted kinetic block moment matrix: use at each (t,x)
the conditional velocity law `(delta_x+delta_(-x))/2`. This observation does
not furnish an actual kinetic law realizing (CAO6.1); no stable lower bound,
jump equation, or legitimate source representation is asserted. The model
only proves that the projected current equation plus a.e. positive covariance
does not, by itself, exclude a nontrivial conserved spatial partition.

There is a stronger **actual free kinetic** example with zero source, which
removes any concern that the bounded drift G caused this failure. In coordinates
t in [1,2], take a mixture of two free populations with total normalization
Z=8+sqrt(2):

- Stationary population: V=0, X_t=Y, initial unnormalized density
  `12 y^2 1_{|y|<1}dy`.
- Ballistic population: V=U, X_t=tU, initial unnormalized density
  `(1+u^2)^(-3/2)1_{|u|<1}du`.

Equivalently use physical time s=t-1 in [0,1] and initial ballistic position
X_0=U. The process is conservative, has X'=V and no velocity jumps or drift.
The initial label is `I=1_{X_1>0}` in the t convention, and it equals
`1_{X_t>0}` at all times almost surely. Both labels have positive mass.

On Omega=(1,2)x(-1,1), set r=(t^2+x^2)^(1/2). The unnormalized projected
density and first two velocity moment densities are

    rho=t^2/r^3+12x^2,        m=tx/r^3,        P=x^2/r^3.

Thus the unnormalized matrix-current density is

    S=[[rho,m],[m,P]] = cof D^2[sqrt(t^2+x^2)+x^4],
    det S=12 x^4/r^3.                                        (CAO6.3)

Direct differentiation gives Div S=0. Also S e_x=0 on x=0, so each colored
current `1_{+/-x>0}S` has zero divergence. In the normalization of CAO1,

    mu=Z^(-1)rho dt dx,        A=S/rho,        G=0.

These are the actual unweighted conditional moment coefficients of the free
law. The projected density is smooth and positive, and the conditional
velocity has positive variance for every x!=0, but the two conserved spatial
colors remain mutually singular.

The same conclusion holds with the exact Gaussian weight of PSH: multiply the
ballistic rank-one matrix by `exp(-(x/t)^2)` and leave the stationary summand
unchanged. Its determinant becomes
`12x^4 exp(-(x/t)^2)/r^3`, still positive off x=0. All weighted sources are
zero because each velocity remains constant. No positive stable lower bound
holds (K=0). Therefore this is an actual-law obstruction to inferring
communication from projected absolute continuity and a.e. conditional
nonflatness alone, not a counterexample to LSP under stable ellipticity or to
the target.

In particular one cannot apply CAO1 on `{det A>=kappa}` by multiplying
(CAO5.2) by that set's indicator: its uncomputed interface divergence would
be exactly the missing term. The reset singular-flux example in
`weighted_variance_singular_flux_probe.md` provides a distinct actual-process
warning about such restrictions.

## CAO7. Precise next obligation

To turn this bridge into progress on the unrestricted target, it would suffice
to show that the actual stable law forces the two positive colors into one
connected open spacetime region where the conditional moment matrix admits a
local uniform lower bound, or to replace that condition with a proved
degenerate-adjoint communication criterion paid by the full original-jump
energy. Merely proving absence of projected singular mass is weaker than
either requirement, as CAO6 shows at the moment-system level.

No singular occupation has been discarded and no positive source has been
restricted illegally. The new conclusion is local communication under an
explicit covariance premise; the remaining obstruction is a measurable or
thin degeneracy set capable of separating the two colors.
