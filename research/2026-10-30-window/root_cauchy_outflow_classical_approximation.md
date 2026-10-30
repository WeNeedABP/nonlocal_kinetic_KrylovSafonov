# Raw reciprocal Cauchy shells: classical approximation at the original final-time edge

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary candidate, author reconstructed; independent audit
PENDING. This is a proper-class extension of CRH, not an unrestricted theorem.

## OCA0. Exact inputs and claimed extension

Read sources: CRH, `../2026-10-29-window/trace_cauchy_raw_reciprocal_interior_holder.md`
(6625bcf793e63f5a8983f6f703e3dc962cf0ff08); CEO and OPR at the paths in
`root_final_continuation_obligations.md`; SCH,
`../2026-10-29-window/trace_sparse_spectrum_holder_class.md`
(58f34d7791c9500987326f5bbebd7ad78efa8765); BCS,
`../2026-10-29-window/trace_bounded_copy_spectrum_uniform_occupation.md`
(9787c61555d466c8384379df896b0bb8ee569412), with its root audit
(ccc89d14cc8716f0b19aa7a1868821e4ca79b5ec).

Use exactly CRH1's d=1, sigma=1 original multiplier on a compact positive
velocity cone, its supplied raw reciprocal sparse shell structure, arbitrary
finite Borel clocks m_j(x), and arbitrary bounded stable extension outside
the live cone. No regularity of the original data at t=1 is assumed here.

CLAIM OCA: the conclusion CRH1.2 holds on

    [t_-,1) x [x_-,x_+] x J1,

with t_->0, [x_-,x_+] compactly inside (-1,1), and J1 compactly inside
the positive live cone J. Constants depend on those margins and the CRH
structural data, but not on proximity to original t=1, the clocks, phases,
or kappa. The full original receiving-strip supremum and source supremum
are the right-hand side. The theorem still concerns only CRH's proper class.

The new ingredient is a bounded classical approximation of a penalized
full-space target equation. SCH is applied only to those classical fields.
No regularity theorem for a bounded-data semigroup is assumed.

## OCA1. A precise approximation lemma for the target coefficient

Let the global target coefficient on a finite new-time interval [s0,s1] be

    a(s,y,r,z)=a0+epsilon sum_j cos(n_j y+m_j(s)r+theta_j)
                                      1_(1<M_j|z|<2),
    n_j=kappa B^j, M_j=sqrt(n_j).

Its disjoint shells have the BCS/SCH representation with D=1. Let eta(r)
be smooth, bounded and nonnegative, with all derivatives bounded. Fix N<infinity.
Suppose G(s,y,r), F(s,y,r) are bounded, Borel in s and continuous in (y,r)
for almost every s. Take a bounded continuous initial datum g0(y,r).
Write A=max(||G||infinity,||g0||infinity), H=||F||infinity.

Let E_N be the literal target-law Feynman--Kac expectation, run backwards
from (s,y,r), with dY_u=-R_u du, coefficient a(s-u,Y_u,R_u,z), and

    W_u=exp(-N integral_0^u eta(R_l)dl),
    E_N(s,y,r)=E[W_(s-s0) g0(Y_(s-s0),R_(s-s0))
      +integral_0^(s-s0) W_u {F(s-u,Y_u,R_u)
                       +N eta(R_u)G(s-u,Y_u,R_u)}du].      (OCA1.1)

BCS3 supplies this actual law, uniqueness, and stable compact containment;
space reflection accommodates the minus sign in the backward transport.
The identity integral W_u N eta(R_u)du=1-W_(s-s0) gives, pathwise,

    ||E_N||infinity <= A+(s1-s0)H.                       (OCA1.2)

There exist globally bounded classical fields E_(N,l), whose coefficients
retain precisely SCH's Fourier bounds, such that E_(N,l)->E_N pointwise
and

    T E_(N,l)=L_(a_l) E_(N,l)+F_l+N eta(G_l-E_(N,l)),
    T=partial_s+r partial_y,
    ||E_(N,l)||infinity <= A+(s1-s0)H+o(1).              (OCA1.3)

The data can be chosen with ||G_l||,||g0_l||<=A and ||F_l||<=H; harmless
o(1) is included only if separate approximations of a null-time representative
are used. On every open velocity set where eta=0, their equation sources
have norm at most H, independent of N and l.

### OCA1a. Coefficient approximation and convergence of actual laws

First retain finitely many shells, in bounded mark ranges. For each finite
list, replace each finite Borel m_j by a bounded smooth m_(j,l) so that

    integral_(s0)^(s1) min(2,R|m_(j,l)-m_j|) ds ->0

for every finite R. Such approximants follow by bounded truncation, then
L1 approximation of the bounded measurable function. This approximates
the phases uniformly on each compact velocity set in time L1. Every head
still has one spatial frequency n_j on its mark shell, variation epsilon,
the same D=1, and the same base B; time smoothing does not multiply the
coefficient by a phase-base cutoff.

For a compact smooth test phi, omitted small shells cost
C_phi sum_(j>J) M_j^(-1), uniformly in the base. Omitted large marks cost
C_phi integral_(|z|>R) |z|^(-2)dz. On the retained finite band, the phase
approximation above makes the generator error tend to zero in time L1,
uniformly on each compact phase set. A diagonal therefore gives a_l with

    integral_(s0)^(s1) sup_(|(y,r)|<=R)
                |(L_(a_l)-L_a)phi| ds ->0             (OCA1.4)

for every R and every test in a countable smooth core.

For each fixed s, L_a phi is continuous in phase and bounded uniformly.
This follows from a finite head and the centered C2 small-mark bound;
arbitrary clocks do not affect phase continuity. The BCS stable estimates
give tightness. Under Skorokhod coupling, phase paths converge at almost
every time; compact containment, (OCA1.4), and dominated convergence pass
the martingale problem. BCS uniqueness identifies every subsequential
limit. Thus the entire a_l law converges weakly from each fixed start.
The small-mark quadratic budget also rules out an extra Brownian component.

### OCA1b. Bounded data approximation in the correct topology

On every compact phase set K, a bounded Caratheodory function is strongly
measurable with values in C(K), because C(K) is separable. It is therefore
approximable in L1(ds;C(K)) by smooth functions. More explicitly, convolution
in phase converges in C(K) for almost every s by phase continuity and in
time L1 by the uniform bound; subsequent time convolution converges in
the same Bochner L1 space. Bounded extensions in s preserve the supremum.
A diagonal over compact sets gives smooth bounded F_l,G_l, with bounded
derivatives at every finite l, preserving their respective suprema and

    integral sup_K |F_l-F|ds + integral sup_K |G_l-G|ds ->0. (OCA1.5)

Choose g0_l smooth bounded with local uniform convergence to g0. Changes
on null new-time sets have zero integral along every path because s-u is
deterministic; no phase occupation absolute continuity is used.

### OCA1c. Direct classical construction for each finite head

For each l the collision coefficient equals a0 off a finite union of
annuli and is smooth in (s,y,r), with bounded PHASE derivatives of every
fixed order uniformly over the finite time slab. Its time derivatives
are bounded only on compact phase sets; m'_(j,l)(s)r need not be globally
bounded. Its difference from the constant a0 operator is a bounded finite-
activity operator on C_b^k for every finite k. Smooth bounded data and
the smooth bounded potential N eta have the same property.

One can construct the classical solution directly by Duhamel iteration.
To avoid an unbounded-transport continuity issue, use characteristic
coordinates H_l(s,q,r)=E_(N,l)(s,q+(s-s0)r,r). The additive stable evolution
then consists of convolutions in (q,r) by the corresponding integrated
stable noise; it preserves the C_b^k norm and is strongly continuous on
bounded uniformly continuous derivatives. A collision at z shifts (q,r)
by (-(s-s0)z,z). On the finite mark band, the residual operator is bounded
on C_b^k, uniformly for s in the fixed interval, with a constant depending
on l,k,N. The transformed smooth coefficient has bounded derivatives as
well, since s-s0 is bounded.

The time dependence of the coefficient need not be continuous in GLOBAL
BUC norm: even a constant original velocity frequency acquires the term
n(s-s0)r after the shear. Accordingly use POINTWISE Dyson integrals, not
a Bochner iteration in C(time;BUC). Each term is integrated at each phase
point against the explicit additive convolution evolutions and finite
mark measures. Its integrands are jointly continuous on compact
time-phase sets and have uniform bounds on every fixed phase derivative.
The dominated convergence theorem defines these integrals, differentiates
them in phase, and proves compact-local joint continuity. The global
derivative bounds give the usual factorial estimate
(C_(l,k,N)(s1-s0))^j/j! in the supremum norm of derivatives up to k.
Thus the series and each finite collection of phase derivatives converge
uniformly, while time continuity is asserted only locally in phase.
Construct for every k and use the same supremum-norm uniqueness estimate
to identify the solutions.

For completeness, the additive generator identity follows first on a
bounded smooth phase function by differentiating its explicit characteristic
convolution, equivalently by the elementary Levy increment formula.
The centered small-mark C2 bound and bounded large-mark tail give an
integrable bound for this derivative, uniformly on the finite time slab.
Apply that identity termwise to the Dyson series using its bounds with
two additional phase derivatives, and interchange time/mark integrals
by the same bound. It yields the pointwise integral equation
partial_s H_l=L0(s)H_l+B_l(s)H_l+f_l(s). Its right side is jointly
continuous locally: split marks at a small and a large cutoff, use
the uniform C2 estimate on the first piece, the bounded tail on the
last, and dominated local continuity on the middle. Consequently
the time derivative exists and is locally continuous. Returning to
(y,r) gives local C1(s,y), C2(r) classical regularity and the displayed
equation. No global BUC continuity in time is required.

The finite-proposal construction for a_l and bounded Ito/Dynkin identify
this classical solution with its Feynman--Kac expression. Equivalently,
successive finite-proposal/variation-of-constants expansions identify
the same solution without differentiating an acceptance indicator.
All suprema in (OCA1.3) follow from this positive representation, not from
the potentially large derivative norms or signed Duhamel bound.

### OCA1d. Convergence of the specific payoffs

For fixed N, the weight W and its integral are continuous under almost-
every-time path convergence, since eta is bounded continuous. The original
F and G are phase continuous for almost every time. On compact phase
paths, (OCA1.5) pays varying-data errors deterministically, and dominated
convergence pays evaluation of the fixed data on converging paths.
Stable compact containment pays the complement. Fixed-time terminal
evaluation of g0 is legitimate because the limiting velocity has no
fixed-time jump atom. The uniform payoff bound then proves pointwise
E_(N,l)->E_N. This completes the approximation lemma.

## OCA2. The actual cutoff residual has the required boundedness and continuity

Fix an artificial upper edge b<1, a lower edge a>0 and a compact new-time
slab inside (-1,1). At this stage b is fixed, so the original classical
field and its derivatives have finite compact bounds. Set u(s,y,r)=f(y,s,1/r)
on the positive live reciprocal cone. Choose a smooth velocity cutoff chi
supported strictly inside a larger live cone, equal to one on the observation
cone; define G=chi u on a<y<b and define G=0 outside that larger velocity
cone. The cutoff is zero in neighborhoods of its velocity edges, so this
is globally classical in receiving velocity and bounded by A=||f||infinity.

Define the ACTUAL residual F=T G-L_a G. Throughout the larger live cone,
including the bases where chi=0, the exact product calculation gives

    F=chi(L_q-L_a)u+chi r h-u L_a chi
                   -integral Delta_z chi Delta_z u a |z|^(-2)dz. (OCA2.1)

This is CRH's exact reciprocal principal-value calculation; it does not
discard the non-even reciprocal drift. Outside the larger cone, G and
its derivatives vanish and its support is a fixed positive distance away,
so the import term is bounded by that separation and A.

Here is the margin dependence needed later. Suppose all cutoff and live-
cone separations are at least c delta, with 0<delta<=1; then
||chi'||<=C/delta and ||chi''||<=C/delta^2. Suppose H is a C^gamma norm of
u on the larger slab/cone, where 0<gamma<1 is at most SCH's exponent.
Split marks at c delta. CRH3 bounds the raw comparison by
C A/delta+C_gamma A[1+log(1+H/A)]. The cutoff test has
|L_a chi|<=C/delta: split its centered second difference at delta.
The cross term on small marks is bounded by

    C/delta integral_0^(c delta) min(A,H z^gamma) dz/z
       <= C_gamma A/delta [1+log(1+H/A)],

and its larger marks cost C A/delta. Therefore, globally in r,

    ||F||infinity <= C_gamma delta^(-1)
       [F0+A log(1+H/A)],  F0=A+||h||infinity.          (OCA2.2)

Use the zero-function convention if A=0. All constants are independent of b.

For each fixed s the finite target heads act continuously in (y,r) on
G. Small-head tails converge uniformly on compact phase sets by the
individual C2 velocity bound times sum M_j^(-1); large receiving tails
are handled by the global bounded cutoff field. Thus L_a G, and hence
F, is phase continuous. It is Borel in s. If the source bound is initially
only almost everywhere in base, phase continuity promotes it to every
phase point for almost every s. Alter the remaining null s set boundedly.
Extend G and F from [a,b] by clipping y to [a,b], and extend in unused
new times boundedly. These extensions retain phase continuity and the
suprema. Set g0=G(s0,.,.), a bounded continuous initial datum.

## OCA3. Penalty removes both spatial boundaries without an exit-map limit

Choose a fixed bounded positive interval K0=[r_-,r_+] lying in the larger
reciprocal cone. Let eta be smooth bounded, eta=0 exactly on K0, positive
outside K0, and eta>=1 on r<=0. The observation cone lies strictly inside
K0. Fix a lower observation margin d>0 and a time length T such that

    r_+ T<d/2.                                          (OCA3.1)

Start the backward target path at s in [s0,s0+T], y in [a+d,b), and
an observation velocity. Let tau be the first exit of its continuous
position Y from (a,b), capped by s-s0. On a genuine spatial exit,

    integral_0^tau eta(R_u)du>0.                        (OCA3.2)

Indeed a zero integral would put R_u in K0 for almost every u. The
identity Y_u=y-integral_0^u R_l dl would then make Y nonincreasing,
so it could not hit b, and y-Y_u<=r_+T<d/2 would preclude hitting a.
This proves (OCA3.2) for every relevant cadlag velocity path. It covers
the lower spatial edge as well as the upper outflow edge.

Apply weighted Dynkin to G up to tau. G has bounded phase support in
velocity, and each artificial strip is strictly inside the original
classical region; localization then bounded convergence is legitimate.
It gives

    G(s,y,r)=E[W_tau G(s-tau,Y_tau,R_tau)
          +integral_0^tau W_u(F+N eta G)(s-u,Y_u,R_u)du]. (OCA3.3)

The same full-space Feynman--Kac payoff for E_N can be split at tau.
At a time exit the payoffs agree. On a spatial exit, the conditional
absolute value of the remaining payoff is at most A+T||F||, using
the pathwise weight identity. No strong-Markov or exit-map continuity
assertion is needed for this bound. Thus

    |E_N(s,y,r)-G(s,y,r)|
       <=(2A+T||F||) E[W_tau; spatial exit].            (OCA3.4)

By (OCA3.2), dominated convergence makes the right side tend to zero
as N->infinity. The artificial edge b is always <1; no original t=1
trace or compact derivative bound at t=1 has been used.

## OCA4. SCH yields an estimate uniform up to the artificial upper edge

Apply SCH first to the CLASSICAL E_(N,l) of OCA1, only in cylinders whose
velocity component lies where eta=0. Their local source is F_l and their
whole receiving-strip supremum is bounded by A+T||F||. The coefficient
a_l retains SCH exactly, so its constants are independent of l,N and b.
Pass l->infinity at each pair of interior points, then N->infinity using
OCA3.4. This transfers the same Holder bound to G, hence to u where chi=1.

To make the absorption precise, fix nested half-open boxes Omega_r^b,
1<=r<=2, whose new-time and velocity widths and LOWER y margin increase
linearly with r, while every upper y edge is the same b. They remain in
the fixed new-time interior and positive live cone, and their lower y
edges stay positive. Put H_b(r)=[u]_(C^gamma(Omega_r^b)). For each fixed
b<1, H_b(2)<infinity by original classical regularity on a larger compact
box. Its value is not assumed uniformly bounded in b or in the solution.

For 1<=r<R<=3/2 let delta=R-r. Use velocity cutoffs with margins c delta
inside the outer cone. Around every requested pair at Euclidean separation
at most c' delta^2, choose a target cylinder of kinetic radius c delta:
its new-time width is of order delta, its velocity width order delta,
and its spatial width order delta^2. Place the initial new-time face a
fixed proportion of that width before the pair. The outer new-time margin
allows this placement. Choose c small enough that the slab T<=C c delta
satisfies r_+ T<d/2, with d the outer LOWER-y margin, of order delta.
No upper-y margin is required, since the approximants exist across b.
The velocity centers remain in a fixed compact cone, so the usual
Galilean spatial drift also stays above the fixed outer lower edge.

After SCH normalization, a C^gamma seminorm costs at most C delta^(-2gamma).
Its normalized source costs delta ||F||. Its receiving bound is
A+T||F||. Pairs separated by at least c' delta^2 cost at most
C A delta^(-2gamma) directly. Inserting OCA2.2, and enlarging the harmless
power since gamma<1, gives for every b

    H_b(r)<=C delta^(-3)
                     [F0+A log(1+H_b(R)/A)].           (OCA4.1)

This slightly weaker power also covers fixed normalization constants;
the direct accounting above gives delta^(-2gamma). All constants depend
only on fixed cone and box geometry and the SCH/CRH structural data.

Normalize by F0. Since A<=F0 and a log(1+x/a) increases in a, (OCA4.1)
reduces to H_b(r)<=C delta^(-3)[1+log(1+H_b(R))]. The explicit CRH5
iteration applies verbatim: use log(1+x)<=eta x+log(1/eta), choose
eta=2^(-6)delta^3/max(C,1), and radii tending geometrically to 3/2.
It yields

    H_b(1)<=C F0,                                      (OCA4.2)

because the final remainder is at most 2^(-6m)H_b(2), which tends to zero
for EACH fixed b. The constant in (OCA4.2) is independent of b.
Let b increase to 1: every requested pair with y<1 eventually lies in
one such box, so the bound passes without an endpoint trace assumption.
Finite covering in the compact new-time and velocity directions, and the
locally bi-Lipschitz inverse map (t,x,v)=(y,s,1/r), prove OCA0's claim.

## OCA5. Audit boundaries

The load-bearing inherited theorem is SCH at its stated global Fourier
scope, together with BCS existence/uniqueness and CRH's exact reciprocal
generator/logarithmic comparison. The added proof constructs classical
finite-head penalized solutions directly, passes only Caratheodory data,
pays BOTH spatial boundaries, and exhausts artificial b<1 only after the
uniform estimate. No full-phase density, continuity of a velocity-exit
functional, regularity at original t=1, or path-law equivalence is used.

The independent audit should reconstruct especially OCA1c's classical
Duhamel construction and OCA4's domains/scalings. Until that audit is
recorded, this file is a candidate and CRH's established status is unchanged.
