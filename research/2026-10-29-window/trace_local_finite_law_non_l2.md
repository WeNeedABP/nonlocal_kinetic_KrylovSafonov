# A finite driftless local kinetic law with no spatial L2 patch

Date: 2026-10-29. Author: `/root/receiver_trace`.
Tempering and bounded-potential route proposed by `/root`.

Status: written proof, using the exact external weighted-superposition
theorem identified below; independent audit requested. This is a LOCAL
sigma=2 diagnostic, outside the exact nonlocal target. It refutes a
universal spatial L2-patch principle for arbitrary local kinetic
martingale laws with merely measurable uniformly elliptic velocity
coefficient. It does not construct a persistent binary label, and it
does not refute the requested Holder estimate.

Input: `coupling_local_adjoint_non_l2_stationary_density.md`, frozen blob
`e0634a8be2224f59bc04179863bde509efe1697f`, independently audited in
`trace_audit_local_adjoint_density.md`.

## FL1. Statement

Fix gamma in [5/2,3), for instance gamma=11/4. The input gives a positive
locally integrable mu and a Borel coefficient a on R^2 such that

    lambda<=a<=Lambda,
    L=v partial_x+a partial_vv,
    L*mu=partial_vv(a mu)-v partial_x mu=0.

For every finite T and every prescribed finite list of polynomial moment
orders there exists a probability law on C([0,T],R^2) with

    X_t=X_0+integral_0^t V_s ds,
    V a continuous martingale,
    d<V>_t=2a(X_t,V_t)dt,

whose one-time phase densities p_t obey

    e^(-Ct)q<=p_t<=e^(Ct)q                           (FL1.1)

for a fixed finite positive density q retaining mu's singularity near
(0,0). The initial density q has all the prescribed moments. In
particular, for every nonempty time interval J and every spatial
interval U containing zero, the spatial occupation density on J x U
fails to lie in L2.

There is also an actual driftless local kinetic law with a Borel
time-and-state velocity coefficient in the SAME ellipticity interval
whose spatial occupation has no L2 density on ANY nonempty open
rectangle J x U contained in (0,T) x (-1,1). This follows by a countable
spatial mixture and ordinary superposition, as proved in FL6.

No assertion of compact or smooth initial density is made. A larger
tempering exponent can pay any fixed finite moment list, but the single
polynomial weight below does not give every moment simultaneously.

## FL2. The two estimates inherited from the explicit profile

Put R=(x^2+v^6)^(1/6), comparable to |x|^(1/3)+|v|. The profile formulas
and their finite positive endpoint limits imply, uniformly off the
phase origin,

    c R^(-gamma)<=mu(x,v)<=C R^(-gamma),
    |D(x,v)|<=C/R,
    D=(partial_v(a mu))/mu.                         (FL2.1)

Indeed, for x!=0 the derivative ratio is

    D=sign(x)|x|^(-1/3) g'(z)/phi(z),
    z=sign(x)v/|x|^(1/3).

The explicit g is C1, and |g'/phi| is bounded on compact angular sets
and O(1/|z|) at both infinities. Thus
|g'/phi|<=C/(1+|z|), which proves the second bound. The first follows
from phi(z) comparable to (1+|z|)^(-gamma).

The derivative partial_v(a mu) is locally integrable: its homogeneous
degree is -(gamma+1)>-4. The input's distributional stationarity
therefore permits multiplication by the smooth weight below and the
ordinary distributional product rule. No spatial derivative of the
coefficient a is used.

## FL3. Polynomial tempering produces a bounded potential

Let S=1+x^2+v^6=1+R^6 and set

    w=S^(-m),
    Z=integral_R^2 w mu dx dv,
    q=Z^(-1)w mu,

where m>0 is chosen large. Kinetic annuli have volume of order R^4;
therefore Z is finite and positive if gamma+6m>4. A moment
|x|^j |v|^k is finite if gamma+6m>4+3j+k. Choose m to pay the specified
finite list, including at least the second velocity and first spatial
moments used below.

The product rule and L*mu=0 give

    L*q=Bq,
    B=a w_vv/w+2D w_v/w-v w_x/w.                    (FL3.1)

This identity holds globally in distributions. The derivatives are

    w_v/w=-6m v^5/S,
    w_vv/w=-30m v^4/S+36m(m+1)v^10/S^2,
    w_x/w=-2m x/S.

Using |v|<=R, |x|<=R^3 and (FL2.1), every term is bounded by a constant
times R^4/(1+R^6)+R^10/(1+R^6)^2. Hence

    |B|<=C<infinity.                               (FL3.2)

The apparently singular D factor is harmless because w_v vanishes to
fifth order in v. The weight need not be exactly one near the origin;
it is smooth, positive, and tends to one there.

One also has

    integral Bq=0.                                 (FL3.3)

To prove this rather than formally test by one, take a smooth compact
cutoff chi_R(x,v)=chi((x,v)/R), equal to one on the Euclidean ball of
radius R. Then

    integral chi_R Bq=integral q L chi_R.

The right side is bounded in absolute value by
C R^(-1) integral |v|q+C R^(-2) integral q and tends to zero. Dominated
convergence on the left is legitimate by (FL3.2). This proves (FL3.3).

## FL4. Precisely checked weighted-superposition interface

External source: V. I. Bogachev, T. I. Krasovitskii, M. Rockner,
F. Russo, S. V. Shaposhnikov, *The superposition principle for solutions
to Fokker--Planck--Kolmogorov equations with potential terms*,
[author-hosted preprint](https://www.sfb1283.uni-bielefeld.de/preprints/sfb25002.pdf),
Theorem 3.2, PDF page 8 (printed page 8). Accessed 2026-10-29.
The standing assumptions on page 1 and mass identity (1.3) on page 2
were read, as was the theorem itself in both text and PDF image.

The theorem applies to a weakly continuous subprobability solution
nu_t of the FPE with Borel nonnegative diffusion matrix A, Borel drift
b, and bounded potential -c0<=c<=0, provided

    nu_t(R^d)=1+integral_0^t integral c dnu_s ds,
    (||A||+|<b,z>|)/(1+|z|)^2 is integrable against nu_t dt.

It supplies a probability solution P of the martingale problem for
the operator WITHOUT c, with initial nu_0 and representation

    nu_t(E)=E_P[exp(integral_0^t c(Z_s,s)ds) 1_{Z_t in E}].

Application here: take z=(x,v), A=diag(0,a), b=(v,0),

    c=-C-B,
    nu_t=e^(-Ct)q dx dv,

where C>=||B||_infinity. Then -2C<=c<=0 and (FL3.1) gives

    partial_t nu_t=L*nu_t+c nu_t.

The mass identity is exact by (FL3.3): both its derivative sides are
-C e^(-Ct). Narrow continuity is immediate. The theorem's growth
integrand is bounded, since |xv|<=|(x,v)|^2/2 and a is bounded.
Local coefficient integrability is also immediate. The initial
measure q dx dv is a probability. Thus all hypotheses are paid.

Since exp(integral c) lies between e^(-2Ct) and one, the representation
implies

    nu_t<=P_t<=e^(2Ct)nu_t,

which is exactly (FL1.1). This step neither assumes martingale-problem
uniqueness nor identifies a formal stationary density with an
invariant semigroup. It directly constructs one conservative law
with the required marginals.

## FL5. Exact kinetic characteristics and persistence of the singularity

The martingale problem initially uses compact smooth test functions.
Localizing the coordinate and coordinate-product tests shows that
X-X_0-integral V ds is a continuous local martingale of zero quadratic
variation, and V-V_0 is a continuous local martingale with bracket
2 integral a ds. The former is zero. Since the latter bracket is at
most 2 Lambda T and q has a finite second velocity moment, V is a
true square-integrable martingale. Thus there is no velocity drift.
The law is supported on finite continuous paths by the cited theorem.

For |x| small, integrate q only over |v|<=|x|^(1/3). On this region
w is bounded below and the change of variables v=|x|^(1/3)z gives

    integral_R q(x,v)dv
       >=c |x|^((1-gamma)/3) integral_{-1}^1 phi(z)dz
       >=c' |x|^((1-gamma)/3).                      (FL5.1)

The same lower bound holds for the actual spatial density at every
t<=T, with an additional factor e^(-CT). For gamma>=5/2 its square
has a divergent integral at x=0. Consequently the occupation measure
cannot have an L2 density on any J x U as in FL1. The conclusion uses
an actual positive-time law, not only a stationary distributional
solution.

## FL6. A common-state coefficient and failure on every spatial patch

Choose a sequence r_n dense in (-1,1) and positive weights omega_n
summing to one. Translate the law from FL1 by r_n in the x coordinate,
and initially sample its index N with probabilities omega_n. The
result is an actual kinetic martingale law with predictable coefficient
a(X_t-r_N,V_t), still between lambda and Lambda. Its phase density is

    p_t^mix(x,v)=sum_n omega_n p_t(x-r_n,v).

The initial moments stay finite because the shifts are bounded. For
any nonempty spatial interval U in (-1,1), choose an r_n in U. The
mixture spatial density dominates the positive omega_n multiple of
that component; by FL5 it is not L2 on J x U for any nonempty J.

For completeness the latent index can be removed from the coefficient.
All the one-time measures above have jointly measurable phase densities;
this follows by the Radon--Nikodym theorem applied to dt P_t and the
narrowly continuous family, with arbitrary values at exceptional times.
Define, wherever the denominator is positive,

    a_bar(t,x,v)
      =[sum_n omega_n a(x-r_n,v)p_t(x-r_n,v)]/p_t^mix(x,v),

and choose any allowed value elsewhere. This is Borel after choosing
Borel versions and remains in [lambda,Lambda]. Summing the individual
weak equations is legitimate by bounded a and the uniform first
velocity moment. Hence p_t^mix solves the conservative FPE for
v partial_x+a_bar partial_vv. Apply the same external theorem with
c=0 to this narrowly continuous probability curve. It supplies an
actual kinetic martingale law with coefficient a_bar and exactly these
one-time measures. The no-L2-patch conclusion is unchanged.

This common-state realization is an existence statement. It does not
assert uniqueness, strong Markov regularity, a smooth initial law, or
the existence of a nontrivial immutable spatial tag.

## Research implication and remaining target obligations

The critical-pressure-to-L2 implication in
`trace_critical_pressure_l2_label_exclusion.md` remains correct. FL1--FL6
show that in the local analogue, a source-independent proof of that
pressure budget for every arbitrary rough kinetic martingale law would
be false. The special two-anchor actual law arising in LSP has extra
structure; this note does not show that its critical pressure diverges.

All arguments in this note use sigma=2. A stable sigma<2 stationary
profile, an appropriate finite-law realization for its nonlocal
generator, and any implication for the exact Holder question require
separate proofs. They must not be inferred from the local result.
