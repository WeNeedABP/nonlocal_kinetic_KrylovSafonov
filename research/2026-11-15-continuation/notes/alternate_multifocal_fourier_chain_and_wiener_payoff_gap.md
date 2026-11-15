# Multifocal Fourier transport, a killed frequency chain, and the payoff norm gap

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **WFC**, version 1.1 (historical provenance clarified).
Status: proved auxiliary smoothing estimate; version 1 independently audited
in `../audits/spatial_audit_multifocal_frequency_chain_and_wiener_gap.md`.
This is not the unrestricted target. Its initial-data Fourier norm is a
real extra hypothesis and is not replaced below by a supremum norm.

Root and this worker independently proposed simultaneous mark bands
with different focal phases as a candidate architecture outside the
bounded-factor and single-focus classes. The frequency-chain and Hardy
argument below were derived by this worker. The exact target remains
the authoritative `docs/research/TARGET.md`.

Historical reconciliation after that independent derivation: FWL,
`research/2026-10-29-window/binary_frequency_lyapunov_wiener_smoothing.md`
(blob `92732d6047a39cd9482d85d8f6a01e712e54442b`), already proves a
positive-time, frequency-uniform Fourier--Stieltjes estimate for the
matched one-dimensional shells of MWP
(`binary_matched_shell_wiener_holder_propagation.md`,
`0cfe7d7a73a10e9d64e348eb2592b9bf08074b0c`). Its complete audit is
`trace_audit_frequency_lyapunov_smoothing.md`,
`64a16bc7a2e09a18954eadbf448a6c66a5bd5379`. Those three files were
reopened and read in full. The single-mode conclusion and the Wiener
versus supremum norm gap are therefore inherited research knowledge.
FWL uses the matched bounds |n_j|<=C_n M_j^(1+sigma) and
|m_j(t)|<=C_m M_j on shells |w|~M_j^(-1), with arbitrary measurable
time phases. The Hardy-renewal proof below instead removes every
mark/frequency matching hypothesis for finite rows of the multifocal
form WFC1, in any dimension. These are distinct scopes: WFC does not
claim FWL's infinite-head realization or arbitrary retimed phases, and
FWL's matched-shell generator estimate does not imply WFC's arbitrary
finite frequency geometry. No bounded-data theorem follows from either.
Version 1.1 changes only this provenance and the status line; version 1
is preserved in `../versions/`.

## WFC1. One actual row and two different Fourier equations

Normalize the symmetric stable measure nu_sigma so that

    integral (1-cos(eta.w)) nu_sigma(dw)=|eta|^sigma,
                          0<sigma<2.

Fix a0>epsilon>=0. Let B_1,...,B_N be pairwise disjoint even measurable
mark sets whose union has finite nu_sigma mass and stays away from zero.
All marks outside their union retain the constant coefficient a0.
Fix p_n=(xi_n,zeta_n) in R^(2d), and consider the ONE smooth-in-base row

    q(t,x,v,w)=a0+epsilon sum_n 1_(B_n)(w)
                     cos[xi_n.x+(zeta_n-t xi_n).v].             (WFC1)

It lies in [a0-epsilon,a0+epsilon], is even in the original physical
increment, and retains the complete stable small core and large tails.
The multiplier in the target's unnormalized convention is c_(d,sigma)q.
The multifocal example has d=1 and zeta_n=xi_n T_n, with different T_n.
All bounds below are independent of N, every frequency, every focus,
and the finite mark-union intensity.

Set z=(a,v)=(x-tv,v) and

    g(t,a,v)=f(t,a+tv,v),
    eta_p(t)=l-t k,        p=(k,l),
    A_p(t)=|eta_p(t)|^sigma,
    A_n(t,p)=integral_(B_n)(1-cos[eta_p(t).w]) nu_sigma(dw).

The jump in z is (-tw,w). Consequently

    0<=sum_n A_n(t,p)<=A_p(t).                              (WFC2)

For the original classical equation T f=L_q f, the transformed FIELD
satisfies g_t=L_t g. Write a finite or absolutely summable Fourier
expansion g=sum_p c_p exp(i p.z). Its exact coefficient equation is

    d c_p/dt=-a0 A_p(t)c_p
       -(epsilon/2) sum_n [A_n(t,p-p_n)c_(p-p_n)
                          +A_n(t,p+p_n)c_(p+p_n)].          (WFC3)

The off-diagonal band symbol is evaluated at the INPUT frequency.
Coincident frequencies are collected, or may be kept as distinct labels
and pushed forward afterward; the latter only enlarges absolute norms.

There is a different exact equation for an ACTUAL FORWARD physical law
with X'=V and this same row. For its free-coordinate characteristic
function R_t(p)=E exp[-i p.(X_t-t V_t,V_t)],

    d R_t(p)/dt=-a0 A_p(t)R_t(p)
       -(epsilon/2) sum_n A_n(t,p)
                           [R_t(p-p_n)+R_t(p+p_n)].         (WFC4)

Here the symbol is at the OUTPUT frequency. The exponential test has
bounded derivatives in the free coordinates and the centered small
increment is integrable, so this weak identity needs no velocity first
moment, including sigma<=1. Physical X may have the usual unbounded
transport, but it cancels exactly in X-tV.

WFC3 and WFC4 are transposes. The proof below uses WFC3. It does not
silently identify the nonautonomous field equation with the forward
law's same-chronology transition operator. In particular its auxiliary
frequency process is not a native kinetic path or a tagged population.

## WFC2. Positive domination of the field coefficients

At frequency p and time r, define an auxiliary jump chain with rates

    p -> p+p_n and p-p_n, each at rate (epsilon/2) A_n(r,p),

and killing rate

    a0 A_p(r)-epsilon sum_n A_n(r,p)
                              >=(a0-epsilon) A_p(r).        (WFC5)

The sum of transitions and killing is exactly a0 A_p(r). Because the
finite union of mark sets has finite intensity, the total transition
rate is bounded by 2epsilon nu_sigma(union B_n) for each fixed row.
Thus no explosion is needed in this construction. Its constants will
not enter the estimates.

Replacing each negative off-diagonal coefficient in WFC3 by its
absolute value gives this chain's forward equation. The absolutely
convergent Duhamel path expansion, or termwise comparison of its finite
path sums, therefore dominates |c_p(t)| by the positive chain started
from masses |c_p(s)|. Its total surviving mass is at most the initial
Fourier l1 mass. The same construction works for a finite Fourier
measure; its total variation is the initial norm.

For a terminal nonnegative weight W_t(p), let U_m(s,p) be the surviving
expected weight at time t, retaining paths with at most m transitions.
With

    D_p(s,r)=exp[-a0 integral_s^r A_p(u)du],

the exact nonnegative recursion is

    U_m(s,p)=D_p(s,t) W_t(p)
       +(epsilon/2) sum_n integral_s^t D_p(s,r) A_n(r,p)
                    [U_(m-1)(r,p+p_n)+U_(m-1)(r,p-p_n)]dr,  (WFC6)

where U_0 is the first term. In particular the total continuation
weight in this recursion is bounded using epsilon A_p(r), not N
times that quantity. This is where disjoint physical mark bands matter.

## WFC3. A uniform kinetic Hardy renewal estimate

For an affine vector a-u b and sigma>0 there is the explicit endpoint
estimate

    integral_0^h |a-u b|^sigma du
       >=c_e h |a-hb|^sigma,      c_e=2^(-sigma-2).          (WFC7)

To prove it write the affine vector, backward from its endpoint y,
as y+theta z for theta in [0,1]. If |z|<=2|y|, the first quarter has
norm at least |y|/2. If |z|>2|y|, the last quarter has that norm.
The displayed integral bound follows in either case. This argument
works for every vector dimension and every positive sigma.

Consequently, for r>s and J=integral_s^r A_p,

    A_p(r) D_p(s,r)
       <=[c_e^(-1)/(r-s)] J exp(-a0 J)
       <=c_e^(-1)/[e a0(r-s)].                            (WFC8)

For 0<=theta<1 define

    D_sigma(theta)=2^theta
             +(c_e^(-1)/e)[2^theta/(1-theta)-1].

Then, uniformly over s<t and every p,

    integral_s^t D_p(s,r) A_p(r)
                         [(t-s)/(t-r)]^theta dr
                         <=D_sigma(theta)/a0.             (WFC9)

Here are the endpoint details. At theta=0 the integral is
(1-D_p(s,t))/a0, at most 1/a0. For r in the first half of [s,t],
the excess factor is at most 2^theta-1. On the second half use WFC8
with r-s>=(t-s)/2 and integrate the excess explicitly:

    integral_(1/2)^1 [(1-u)^(-theta)-1]du
                    =2^(theta-1)/(1-theta)-1/2.

Adding these two excess estimates gives exactly WFC9. Thus
D_sigma(theta) tends to one as theta decreases to zero. Choose once
and for all

    0<theta<min(1,1/sigma),
    (epsilon/a0) D_sigma(theta)<1.                         (WFC10)

This is possible at EVERY fixed positive contrast reserve a0-epsilon.
No small-contrast assumption is hidden in the choice; the resulting
theta may be small at large contrast.

## WFC4. Uniform frequency moments at positive time

Put

    beta=sigma theta/(1+sigma),       gamma=sigma theta,
    W_t(k,l)=|k|^beta+|l-t k|^gamma.

Both exponents lie in (0,1), and gamma<sigma. Orthogonal projection
onto k and minimization of the scalar intercept give

    integral_s^t |l-u k|^sigma du
       >=c_x |k|^sigma (t-s)^(1+sigma),
                     c_x=1/[2^sigma(1+sigma)].             (WFC11)

Together with WFC7 at the terminal endpoint, this proves

    D_p(s,t) W_t(p)<=C_0 (t-s)^(-theta),                   (WFC12)

with C_0 depending only on a0,sigma,theta. For example the two
contributions to C_0 may be taken as

    [beta/(e sigma a0 c_x)]^(beta/sigma)
         and [theta/(e a0 c_e)]^theta.

Induct in WFC6 using WFC2, WFC9 and the hypothesis
U_(m-1)(r,q)<=C(t-r)^(-theta), uniformly q. It gives

    U_m(s,p)<= [C_0+(epsilon/a0)D_sigma(theta) C]
                                                     (t-s)^(-theta).

Thus every m satisfies the same bound with

    C=C_0/[1-(epsilon/a0)D_sigma(theta)].                  (WFC13)

Monotone convergence in the nonnegative path expansion removes m.
Integrating against the initial absolute Fourier mass yields the
concrete estimate

    sum_p [|k|^beta+|l-tk|^gamma]|c_p(t)|
       <=C(t-s)^(-theta) sum_p |c_p(s)|.                   (WFC14)

The analogous statement holds with integrals for Fourier measures.
In addition sum|c_p(t)|<=sum|c_p(s)|. Neither estimate depends on
the number of simultaneous mark templates, their frequencies/foci,
or the total finite-head proposal rate.

For completeness, the Fourier solution is connected to the original
classical row at each fixed finite N, not to a frozen proxy. The
nonconstant part is a finite-rate bounded operator on every C_b^m,
with finite (possibly large) base derivatives. Duhamel iteration about
the complete additive stable transport evolution constructs the
classical solution for a finite Fourier initial polynomial; the same
iteration gives WFC3. The maximum principle, equivalently the reversed
physical-time finite-interlacing formula, gives uniqueness among bounded
classical solutions. No uniform derivative bound is used. The estimates
above are uniform only after this actual fixed-row construction.

## WFC5. What is regularized, and the exact remaining norm gap

Returning to physical coordinates, a Fourier mode at time t is
exp(i[k.x+(l-tk).v]). Since |exp(iu)-exp(iv)|<=C_alpha|u-v|^alpha
for 0<alpha<=1, WFC14 implies, at every positive t-s,

    |f(t,x,v)-f(t,x',v')|
       <=C(t-s)^(-theta) ||f(s)||_W
                          [|x-x'|^beta+|v-v'|^gamma],       (WFC15)

where ||.||_W denotes the total variation of the specified initial
Fourier measure (or the coefficient l1 norm for a polynomial).
The initial norm may be minimized over equivalent representations.
This proves a structural positive-power obstruction to Fourier pumping
from a single initial mode, or from any uniformly bounded-Wiener family,
for WFC1 even as N tends to infinity. The same estimate may be
integrated against a common initial velocity receiver. Time reversal
and spatial reflection of the multifocal form simply change the focal
constants, so the bound also applies to the corresponding terminal
payoff test for the UNWRAPPED, globally linear physical transport after
that exact change of variables. It is not asserted for PCE's different
periodic transport b(v) outside the equation velocity region: that
transport does not have the free-coordinate clock eta_p(t)=l-tk.

For an inhomogeneous Fourier source, Duhamel adds the explicit cost
C integral_s^t (t-r)^(-theta)||h(r)||_W dr. This is not an estimate
by the original target's source supremum norm.

There is NO uniform inequality ||phi||_W<=C||phi||_infinity for arbitrary
bounded terminal classifiers. In particular WFC15 is not a total-
variation continuity theorem, not a projected occupation-density
estimate, and not a proof of the full target in WFC1. A decoder with
growing Fourier l1 norm can escape the stated bound. A quantitative
necessary condition follows directly: a terminal payoff with norm
M_N creating initial-point gap Delta_N at spatial distance delta_N
over a fixed positive duration must satisfy

    M_N>=c Delta_N delta_N^(-beta).                         (WFC16)

The constant is structural for this architecture. Any claimed
subpower countersequence must pay this decoder norm growth; a single
large frequency by itself does not pay it, since one exponential has
Wiener norm one.

## WFC6. Two concrete classifier checks, without an arbitrary-Boolean claim

First, a bounded average of the terminal carrier modes,

    phi_N(z)=N^(-1) sum_(n=1)^N cos(p_n.z+alpha_n),

has Wiener norm at most one, regardless of lacunarity or frequency
size. Therefore common-row initial laws from nearby phase points
cannot have a fixed difference in this average over a fixed positive
duration in WFC1. An opposite-bias Riesz product model that predicts
such an average separation cannot be substituted for the actual
common-row evolution. Singularity of two separately engineered
terminal Riesz marginals does not establish their common-row origin.

Second, let P(y_1,...,y_N) be multilinear and |P|<=1 on [-1,1]^N.
Its unique expansion P=sum_(S subset [N]) a_S product_(j in S)y_j
has sum_S a_S^2<=1 by Parseval on the Boolean cube. Hence

    ||P(cos(p_1.z),...,cos(p_N.z))||_W
       <=sum_S |a_S|<=2^(N/2).                            (WFC17)

This gives an explicit degree/bit-count cost for this particular
bounded interpolant. It covers the multilinear extension of any
Boolean function on the vertices. It does NOT identify that extension
with the discontinuous function of the signs of cosines, nor with
an arbitrary Bayes classifier for a Riesz model. Those functions may
have much larger or infinite Wiener norm. Sidon or hypercontractive
terminology cannot remove this distinction.

Consequently a proposed N-bit decoder of the precise form WFC17 has
gap at most C 2^(N/2) delta_N^beta. If log(1/delta_N)/N tends to infinity,
it cannot supply a lower gap of order exp(-cN) for any fixed finite c.
This is a concrete restriction on that decoder construction; no
restriction on all bounded N-bit readout rules has been proved.

## WFC7. Scope against the repository's existing results

HHC already covers bounded Hilbert mark-factor norm, including fixed
template number and arbitrary time switches. WFC1 with growing N need
not have that uniform factor norm. NFH covers one common normal focal
coordinate, while WFC1 permits a different focus in every band.
The new estimate trades those coefficient restrictions for a different
initial/source Fourier norm. It does not supersede either exact
classical Holder theorem.

CP9 in `../../legacy-root/notes/undated/counterexample_probe.md`, blob
`af3b2eb21f418a3d8942e6d967aa2eef46b9c316`, already proves a projected
spacetime L2 bound for an explicitly prescribed lacunary multifocus
PRODUCT density and its stated fresh-retiming variant. That density
is not assumed here; WFC3 is the actual one-row field equation. The
proof here does not assume that the evolution preserves a product.

The complete native BFT bad-fiber tail estimate, arbitrary bounded
terminal classifier, and a fixed-tuple all-exponent countersequence
remain unresolved. The next specific action is to test the required
Wiener norm of a genuine proposed readout, or to find a common-row
mechanism whose markwise state Fourier variation exceeds the strict
diagonal budget used above.
