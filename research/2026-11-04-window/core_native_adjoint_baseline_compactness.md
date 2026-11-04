# Native Holder control gives a compact baseline-core adjoint pairing

Date: 2026-11-04. Author: /root/core_response.
Status: auxiliary proof candidate; independent audit requested.
Abbreviation: NBC.

This note proves a separate compactness statement for the constant-baseline
part of the signed core response. It uses the native same-time velocity
Holder control in NCI, not a claim that arbitrary smooth approximants retain
that control. The whole time interval is covered, including singular initial
spatial fibres and the true post-jump exit sink.

The actual finite-core forward densities have enough integrated velocity
regularity for this constant-coefficient pairing. Multiplication by the
arbitrary original row is a different issue. Its singular pairing can be
defined through the exact source/Green identity, but no smallness in alpha
is obtained here. The displayed bound loses 1/alpha.

## NBC1. Actual forward law and statement

Fix d>=1, 0<sigma<2, l>0, T<infinity and 0<r<=1. Let an actual kinetic
law have generator

    A_t f = v dot grad_x f + l L_0 f + B_t f,

    L_0 f=(1/2)int delta_w^2 f |w|^(-d-sigma)dw,
    B_t f=int_(|w|>r) b_t(z,w)[f(z+(0,w))-f(z)]nu(dw),

where 0<=b_t(z,w)<=B_* and b is increment even. Set
M=B_*nu{|w|>r}. Tagwise laws are allowed. The row is literal additive
l-stable noise plus finitely many potential proposals on [0,T].
All assertions below concern this NEW actual law.

Let tau be a genuine source exit time, and let p^D_t be its alive
subprobability measure, using the convention tau>t. Let mu_exit be the
joint law of (tau,Z_tau) restricted to tau<=T, with the actual POST-exit
state. Its total mass is at most the initial mass. Write p_0 for the
initial finite measure. No density or velocity moment of p_0 is required
for the analytic estimate.

Let Delta_j^v be a homogeneous smooth velocity Littlewood--Paley block,
with frequency support |eta| comparable to 2^j. Then

    int_0^T ||Delta_j^v p^D_t||_L1(x,v) dt
       <=C 2^(-sigma j) A,

    A=||p_0||_TV+int_0^T||B_t^*p^D_t||_TV dt
                                      +||mu_exit||_TV
       <=2||p_0||_TV+2 M T sup_t||p^D_t||_TV.         (NBC1)

The first bound is also valid when the measures are initially interpreted
distributionally; its finite right side gives the relevant L1 block
representatives. In the literal law the positive-time alive phase law
is already absolutely continuous by domination by the full phase law.

Suppose F(t,x,v) has global velocity Holder seminorm H, uniformly in
(t,x), with

    0<alpha<min(1,2-sigma).

No spatial Holder seminorm enters this analytic estimate. The signed
baseline-core pairing is well-defined by the absolutely convergent
velocity-block series, and

    |int_0^T <p^D_t,L_(<=r) F(t)> dt|
       <=C H A r^alpha
                       [1/alpha+1/(2-sigma-alpha)].      (NBC2)

For a classical bounded compact-velocity F with a bounded relevant
velocity C2/core norm on the occupied source domain, or explicitly
E int_0^(T wedge tau)|L_(<=r)F(t,Z_t)|dt<infinity, this equals the
ordinary actual expectation of its core generator. The assertion concerns
SIGNED spatial averaging. It is not an estimate for
E int |L_(<=r)F(t,Z_t)|dt or for positive core variation.

For J>=log_2(1/r)+2, its high-frequency tail is bounded by

    C H A 2^(-alpha J)/alpha.                           (NBC3)

Its low-frequency tail j<=-J is bounded by

    C H A r^(2-sigma)
             2^(-(2-sigma-alpha)J)/(2-sigma-alpha).      (NBC4)

These estimates supply uniform cutoff errors at each FIXED alpha and r.

## NBC2. A self-contained additive kinetic kernel derivative lemma

Let G_t be the density of

    (int_0^t (t-s)dL_s, L_t),

where L is the symmetric isotropic l-stable Levy process with multiplier l.
Then, for every integer m>=0,

    ||D_v^m G_t||_L1(R^(2d)) <= C_m t^(-m/sigma).        (NBC5)

Mixed x,v derivatives have their corresponding kinetic scaling too.
Here is an elementary proof of the needed integrability, avoiding an
unproved commutation of velocity frequency blocks with free transport.

Choose a nonzero even C-infinity nonnegative psi supported in
1<|w|<3/2, small enough that psi(w)<=|w|^(-d-sigma)/2.
For j=0,1,... peel disjoint deterministic Poisson channels of intensity

    l 2^(j(d+sigma)) psi(2^j w)dw dt.

Their supports are disjoint annuli, and their sum is bounded by the
original stable intensity. Their rates are c_psi l 2^(sigma j).

In channel j, ask for at least one mark in each of the two intervals
[0,1/4] and [3/4,1]. Let J be the first channel for which both occur.
The probability of failure in channel j is at most
2 exp(-c 2^(sigma j)). In particular J is finite almost surely and

    P(J=j)<=C exp(-c 2^(sigma(j-1)))       for j>=1.     (NBC6)

Choose the FIRST mark in each interval in the winning channel.
The winning event and selected times depend on counts/times only.
Conditional on these data and on all other mark values, the two
selected marks remain independent, each with smooth density

    f_j(w)=2^(jd) psi(2^j w)/int psi.

No feedback is involved: this argument concerns the deterministic
additive baseline only. The compensated small-jump limit does not
change the independence of these two selected mark values from the
remaining noise. Evenness gives zero compensating annular drift.

If their times are s_1 and s_2, their endpoint contribution is

    ((1-s_1)w_1+(1-s_2)w_2, w_1+w_2).

Its 2d-dimensional Jacobian has magnitude |s_2-s_1|^d, bounded below
by (1/2)^d; its inverse coefficients are uniformly bounded. The
conditional selected-pair density therefore has L1 derivatives of
order m bounded by C_m 2^(mj). Translation or convolution with the
conditional remaining endpoint law cannot increase those norms.

Average over the winning channel and its times. The sum of the
derivative bounds is finite by (NBC6). This proves that G_1 has L1
derivatives of every order. Exact stable scaling gives

    G_t(x,v)=t^(-d(1+2/sigma))
                 G_1(t^(-1-1/sigma)x,t^(-1/sigma)v),

and proves (NBC5). Only the stated deterministic baseline is used.

## NBC3. Output velocity blocks do not commute with streaming

Let S_t be the forward additive kinetic semigroup, and let
Phi_t(x,v)=(x+t v,v). Its exact action on an arbitrary finite measure is

    S_t mu = G_t * (Phi_t)_# mu,                         (NBC7)

where the convolution is in the full phase variables. The pushforward
preserves total variation. Apply the velocity block to the OUTPUT
kernel G_t, not to the incoming measure and not through Phi_t.

For an even integer m>sigma, the compact-annulus Fourier multiplier
of Delta_j factors through 2^(-mj) times an m-th velocity derivative
and an L1-bounded convolution multiplier. Consequently (NBC5) gives

    ||Delta_j^v S_t mu||_L1
       <=C min{1,2^(-mj)t^(-m/sigma)}||mu||_TV
       =C min{1,(2^j t^(1/sigma))^(-m)}||mu||_TV.       (NBC8)

This estimate is uniform in ALL spatial frequencies. In particular,
the kinetic shear of a pure velocity Fourier block at the input is
irrelevant: no such input-block identity has been used.

Since m>sigma,

    int_0^infinity min{1,2^(-mj)t^(-m/sigma)}dt
                                      <=C 2^(-sigma j). (NBC9)

This is the one-full-order integrated smoothing used below.

## NBC4. Mild balance with the actual exit measure

The finite coarse operator satisfies

    ||B_t^*mu||_TV<=2M||mu||_TV.                         (NBC10)

For densities it maps L1 to L1 with this bound; the measure version
is equally immediate from its bounded jump rate.

The alive law has the exact forward balance

    p^D_t=S_t p_0
         +int_0^t S_(t-s)(B_s^*p^D_s)ds
         -int_([0,t]) S_(t-s) mu_exit(ds,dz).           (NBC11)

The last integral starts its additive evolution at the ACTUAL
post-exit phase. It is a sink formula, not a process restart.
For a bounded smooth terminal test f, apply stopped Ito to
S_(t-s)^*f up to t wedge tau. Its additive generator cancels the
backward time derivative. The terminal contribution on tau<=t is
S_(t-tau)^*f(Z_tau), proving (NBC11) by duality. Localization covers
the usual unbounded derivative factors in the kinetic test; one may
first use compact tests and bounded source/phase stopping.

For the time-integrated estimate, any possible age-zero term at an
exit time is immaterial on the dt diagonal. Apply Delta_j, then
(NBC8), triangle inequality and Tonelli. The initial term contributes
C 2^(-sigma j)||p_0||. The coarse source contributes the same factor
times int||B_s^*p^D_s||ds. The exit sink contributes that factor
times its total mass. This proves (NBC1).

Thus singular initial fibres and singular exit locations do not
require a fictitious globally smooth initial density. Their finite
total masses are charged explicitly.

## NBC5. The adjoint pairing and its dyadic summability

Choose a companion block tilde Delta_j equal to one on the frequency
support of Delta_j and supported in a fixed enlarged annulus.
The seminorm assumption gives

    ||Delta_j F||_infinity<=C H 2^(-alpha j),
    ||D_v^2 Delta_j F||_infinity<=C H 2^((2-alpha)j).

These follow by subtracting F(t,x,v) in the velocity convolution,
whose kernel and differentiated kernel have zero mean. Constants
are uniform for alpha in a fixed small range.

The core operator on this band obeys

    ||L_(<=r) Delta_j F||_infinity
       <=C H 2^(-alpha j)
                    min{r^(2-sigma)2^(2j),2^(sigma j)}.  (NBC12)

Indeed integrate min{2^(2j)|w|^2,1} against nu on |w|<=r.
By the companion projection,

    <p^D_t,L_(<=r)Delta_j F>
       =<tilde Delta_j p^D_t,L_(<=r)Delta_j F>.

Using (NBC1) and summing absolute values of these TIME-INTEGRATED
scale pairings bounds the result by

    C H A sum_(j in Z)
       min{r^(2-sigma)2^((2-sigma-alpha)j),2^(-alpha j)}.

Split the sum at j approximately log_2(1/r). The two geometric sums
are finite precisely in the displayed range alpha>0 and
alpha<2-sigma, and give (NBC2). Restricting the sums gives (NBC3--4).

For a fixed classical compact-velocity field whose relevant velocity
C2/core norm is bounded on the occupied source domain, finite partial
sums converge to its core generator in a norm allowing integration
against the finite alive law: the high-frequency approximation
converges in that classical core norm, and the large-scale low-pass
part has second derivative tending to zero. This identifies the series
with the actual classical pairing. More general classical fields
require an explicit integrable-core/dominated-approximation condition;
compact velocity support alone does not bound derivatives in x. For the limiting Holder field, the convergent series is
the definition of this adjoint pairing; no pointwise principal value
is thereby asserted.

## NBC6. Native localization without changing a receiving core

Use NCI's native W_n, source cylinder |x|,|v|<L_n and full classical
control on the larger box |x|,|v|<=4L_n. Its spatial cutoff is already
one on |x|<=2L_n and zero outside |x|<=3L_n.

Take a smooth velocity cutoff chi(v/L_n), equal to one for |v|<=2L_n
and zero for |v|>=3L_n, and put

    F_n(t,x,v)=chi(v/L_n) W_n(t,x,v).                    (NBC13)

For all large n and every alive source, F_n=W_n at the source and
at EVERY receiving core point |w|<=r. Hence

    L_(<=r)F_n=L_(<=r)W_n        before the true exit.   (NBC14)

There is no source transport commutator: T chi(v/L_n)=0.
The earlier spatial cutoff has no source commutator either, since
it is identically one on a neighborhood of the stopped x sources.

The native local Holder bound and polynomial envelope give

    [F_n(t,x,.)]_(C^alpha(R^d))<=C                    (NBC15)

uniformly in n,t,x. The product estimate is
C([W_n]_(C^alpha(B_4L_n))+L_n^(-alpha)||W_n||_(B_4L_n)).
The second term is uniformly bounded by NCI's polynomial envelope.
For one point outside B_4L_n the separation from the support is
at least L_n, which gives the same bound directly. The spatial
cutoff only multiplies each velocity slice by a number in [0,1].

These fields still converge to U_alpha locally uniformly, and retain
the uniform polynomial envelope. Thus NBC2--4 apply with H bounded
independently of n, on the ACTUAL killed density of the newly built
finite-core law.

For later Green identities, replacing W_n by F_n changes a coarse
collision only through receivers beyond 2L_n. From a valid source
|v|<=L_n those require |w|>=L_n. The true polynomial tail yields

    |L_(a,>r)(F_n-W_n)(t,z)|
                                      <=C L_n^(alpha-sigma) (NBC16)

there, for every admitted bounded row a. At a true exit the endpoint
replacement costs at most C L_n^(alpha-beta) in expectation, by
NCI's actual maximal beta moment and its true post-exit envelope.
Both costs vanish. No far receiving value is silently deleted.

## NBC7. Fixed-alpha compactness of the baseline-core observable

Fix alpha in the displayed range and fix r. Suppose the actual
occupation measures p^D_n(t,dz)dt have a weak subsequential limit,
with uniform tightness on [0,T] times phase. This holds along
ordinary tight subsequences of the finite-core laws. In particular
it holds for CSL's stronger entire-path total-variation convergence.
The stable maximal beta moment pays the phase tails and true exits.

For every fixed velocity block j,
L_(<=r)Delta_j F_n converges locally uniformly to
L_(<=r)Delta_j U_alpha. Its global sup norm is bounded by (NBC12),
uniformly in n. The velocity convolution tails are controlled by
the native polynomial envelope, and all local receivers are covered
by local uniform convergence. Therefore each fixed-block pairing
converges against the weak occupation measures.

The uniform high- and low-frequency bounds (NBC3--4) permit passage
through the full series. Consequently

    E_(Q_n) int_0^(T wedge zeta_n)
                     e_I l L_(<=r)W_n(t,Z_t)dt

has the limit given by the adjoint series on the limiting ACTUAL
tagged occupation and U_alpha. Apply the argument separately to
the two nonnegative tagged densities, then subtract. The proof
does not require equality of old and new occupations and does not
use a positive-core budget.

This is additional to CSL's derivative-free compactness of the
DIFFERENCE response: the constant-baseline core term itself now
has a controlled and unambiguous fixed-alpha limit on its selected
new-law occupation. Weak occupation convergence is sufficient
for this particular term.

## NBC8. The original row and the exact Green identity

For each native prelimit define on the same stopped law

    B_n=E int e_I l L_(<=r)W_n,
    C_n=E int e_I L_(k_n,<=r)W_n,
    D_n=E int e_I T W_n,

and define the corresponding original and new finite coarse terms
K_n^coarse and A_n^coarse. Let

    E_n=E e_I[W_n(S_n,Z_(S_n))-W_n(0,Z_0)],
    G_n=E int_0^(S_n) e_I g_n.

The two exact identities are

    E_n=D_n+B_n+A_n^coarse,
    G_n=D_n+C_n+K_n^coarse.                            (NBC17)

Thus J_n=B_n-C_n=E_n-G_n+K_n^coarse-A_n^coarse,
as in SCG/CSL. NBC7 passes B_n separately. Endpoint and coarse
convergence then pass D_n. Under CSL's paid common original coarse
weak-star limit, they pass C_n as well. The original singular core
pairing can consequently be DEFINED in this limiting adjoint sense:

    C=-D-K^coarse                 when G_n->0.          (NBC18)

This definition uses the exact native source equation and the same
new-law occupation. It does not assert that
int k_bar delta_w^2 U_alpha nu(dw) exists pointwise, nor that the
coarse weak-star row has acquired a freely selectable realizing
extension below r.

The equivalent Green pairing for D moves the transport derivative
onto the actual forward equation. It contains the initial/terminal
values, the true exit sink, the baseline term of NBC2 and the finite
coarse action. Those boundary terms are essential. A statement that
the source is small therefore does not make D, B or C separately
small; it only supplies their displayed relation.

## NBC9. A specific sufficient row-weighted adjoint norm

The obstacle to a direct integration by parts for the original row
is explicit. For one tag put

    q^w(t,z)=(l-k(t,z,w))p^D_t(z).

A sufficient norm controlling its core pairing with a velocity
C^alpha field is

    R_(alpha,r)(p,k)
      =sum_(j in Z) 2^(-alpha j)
          int_0^T int_(|w|<=r)
              min{1,2^(2j)|w|^2}
              ||tilde Delta_j^v q^w(t,.)||_L1 nu(dw)dt, (NBC19)

where the L1 norm integrates the phase variable z. If (NBC19) is finite, the standard frequency duality and second-
difference bound give

    |(1/2)int p^D(l-k)delta_w^2F nu(dw)dt|
                                  <=C H R_(alpha,r)(p,k). (NBC20)

The expression is read first through finite frequency/mark cutoffs,
then by its absolutely convergent bound. A vanishing sum of these
norms for the two tags is one sufficient, concrete payment condition.

The regularity proved for p alone does not control multiplication
by arbitrary bounded k(t,z,w). For instance, when lambda<Lambda, on a one-dimensional
velocity torus take p=1, k_N(v,w)=k_0+c cos(Nv), independent of w,
with values in [lambda,Lambda], and F_N=N^(-alpha)cos(Nv).
Then [F_N]_C^alpha is uniformly bounded, p is smooth, but the
STATIC signed core pairing has size comparable to

    c N^(sigma-alpha)

as N->infinity with r fixed. The multiplier can be calculated
directly from int_(|w|<=r)(1-cos(Nw))|w|^(-1-sigma)dw,
which is comparable to N^sigma. This is only a multiplication
countertest. These F_N do NOT have the small native homogeneous
source, so it is not a counterexample with all NCI hypotheses,
and it is not a target refutation.

What the exact source identity adds is NBC17--18, which defines
the cancellation of that potentially singular original-row term.
It does not furnish a favorable sign for the surviving cancellation.

## NBC10. Remaining quantitative obligation

For alpha<=min(1,2-sigma)/2 the available baseline estimate is

    |B_n|<=C(1+M_r T)r^alpha/alpha.                     (NBC21)

Its fixed-alpha compactness is useful and excludes an uncharged
singular-core passage. As alpha tends to zero at fixed r, however,
it does not tend to zero. The exact source relation leaves the
signed difference J_bar in CSL9; no argument here bounds that
difference by o(1).

A closing adjoint proof would need additional cancellation or a
vanishing row-weighted response such as NBC19, derived from the
native equation and sharp normalization. The old full-TSC budget
still cannot be inserted on this new finite-core population.

Sources inspected: root_native_classical_failure_interface.md (NCI);
challenge_signed_finite_core_gate.md (SCG);
challenge_smooth_selector_signed_limit.md (CSL), frozen
11a28b6ac5c30d043c2068c73d5369eeec0cda7c.
The additive kernel derivative proof and the integrated dyadic
argument are reconstructed in full above.
