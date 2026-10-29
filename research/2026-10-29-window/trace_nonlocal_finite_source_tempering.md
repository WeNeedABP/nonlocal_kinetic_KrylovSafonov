# Fast tempering gives a finite positive source and prescribed initial moments

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: analytic subsolution lemma; the actual-law passage uses the
separate finite-source comparison/superposition interface.

This supplements `trace_nonlocal_tempering_bounded_potential.md` (NTP).
NTP's slowly varying weight pays a bounded potential but need not pay a
first initial velocity moment. The faster weight here pays any finite
list of initial polynomial moments. Its positive potential is generally
unbounded, so the bounded-killing lemma alone does not apply.

## FST1. Statement

Assume exactly NTP1's stationary input and profile hypotheses, with
1<sigma<2, p=1+sigma and 2<gamma<p. Let

    F=a mu,
    w=(1+x^2+|v|^(2p))^(-m),
    Z=integral w mu,
    q=Z^(-1)w mu,

where m is sufficiently large. Then

    L*q is an L1 function,
    L*q>=-Cq,
    integral L*q=0.                                (FST1.1)

In particular S=Cq+L*q is nonnegative, belongs to L1, and has mass C.
For every finite T,

    partial_t(e^(-Ct)q)
      =L*(e^(-Ct)q)-e^(-Ct)S                       (FST1.2)

is an exact finite-source subsolution identity. The density q retains
the spatial lower bound c|x|^((1-gamma)/p) near zero.

The moment |x|^j |v|^k is finite whenever

    gamma+2pm>p+1+pj+k.                            (FST1.3)

Thus m can pay any specified finite list. The weight is C2 (indeed
more regular) because p>2; no integer power of v is required.

## FST2. Pointwise lower bound for the commutator

Put R=|x|^(1/p)+|v|. Uniform profile bounds give

    F comparable to R^(-gamma),
    |F_v|<=C F/R,
    |F_vv|<=C F/R^2.

As in NTP, the product rule is

    L*(w mu)=[I_sigma,w]F-v w_x mu.                (FST2.1)

The transport ratio is bounded: |v w_x/w|<=C, since its numerator
has order R^(p+1) and its denominator is comparable to 1+R^(2p).

For the commutator, first take |h|<=R/4 and symmetrize. On this region
the weight and F are comparable to their values at v. If R<=1,

    |w_v|/w<=C R^(2p-1),
    |w_vv|/w<=C R^(2p-2).

The centered numerator is therefore bounded in absolute value by
C w F R^(2p-2)h^2, and its stable integral by
C w F R^(2p-sigma)<=C w F. If R>=1, the two derivative ratios are
bounded by C/R and C/R^2, giving the bound C w F R^(-sigma).

For the remaining marks |h|>R/4, a negative commutator integrand
can occur only when w(v+h)<w(v), hence only when |v+h|>|v|. On that
set F(v+h)<=C F(v), by the profile comparison. If R>=1, simply
bounding the negative weight difference by w(v) gives C w F R^(-sigma).
If R<=1, then |v|<=R<4|h| and

    [w(v)-w(v+h)]_+/w(v)
       <=C min(|h|^(2p),1).

Its stable integral is uniformly finite because 2p>sigma. Hence

    [I_sigma,w]F>=-C w F>=-C' w mu.                (FST2.2)

The estimate also holds uniformly for symmetrically truncated stable
operators. Large positive incoming terms were not discarded from an
absolute estimate; only a lower bound is being proved here.

## FST3. Absolute integrability of the full commutator

The algebraic identity

    [I_sigma,w]F=F I_sigma w+Gamma_sigma(w,F),
    Gamma_sigma(w,F)
      =integral [w(v+h)-w(v)][F(v+h)-F(v)]
                                                |h|^(-1-sigma)dh
                                                               (FST3.1)

is useful for L1, without any sign assumption on Gamma.

Set b=(1+x^2)^(1/(2p))>=1 and W(u)=(1+|u|^(2p))^(-m), so
w(x,v)=b^(-2pm)W(v/b). Choose 2pm>1. The elementary stable split
at half the source distance gives, uniformly also for a small-mark
truncation at any epsilon in (0,1],

    |I_sigma^epsilon W(u)|
       <=C(1+|u|)^(-1-sigma).                     (FST3.2)

On bounded u this follows from bounded second derivatives. On large
u the local Hessian term decays as |u|^(-2pm-sigma), and the incoming
mass term as |u|^(-1-sigma); the latter dominates since 2pm>1.

Consequently

    |I_sigma w(x,v)|
       <=C b^(-2pm-sigma)(1+|v|/b)^(-1-sigma).

For r=|x|^(1/p), the integral of F in v is C r^(1-gamma). Thus for
|x|<=1, integral F|I_sigma w|dv<=C r^(1-gamma), integrable in x
because gamma<p+1. For |x|>=1, b is comparable to r, and the bound
is C r^(1-gamma-2pm-sigma). Including dx=p r^(p-1)dr gives exponent
1-gamma-2pm<-1. Hence F I_sigma w belongs to L1 globally.

For Gamma's small marks, use the fundamental theorem of calculus on
both differences. Uniformly for |h|<=1 and s,t in [0,1],

    integral_R^2 |w_v(x,v+s h) F_v(x,v+t h)| dx dv
       <=C integral_R b^(-2pm-1) r^(-gamma) dx<infinity. (FST3.3)

Indeed sup_v |w_v|<=C b^(-2pm-1), and
integral |F_v(x,v)|dv<=C r^(-gamma). Near x=0 the last integral is
finite precisely because gamma<p. At infinity its radial exponent
is p-gamma-2pm-2<-1. It follows that the integral over (x,v) of the
absolute product of differences is bounded by C h^2. The stable
small-mark integral is finite.

For |h|>1 bound the product of differences by

    [w(v+h)+w(v)][F(v+h)+F(v)].

The two diagonal terms integrate to the finite mass of wF times the
finite large-mark rate. The cross terms reduce by translation to
integral F Jw, where

    Jw(v)=integral_{|h|>1}w(v+h)|h|^(-1-sigma)dh.

Since Jw=I_sigma^{>1}w+c_sigma w, its integral against F is finite
by the same scaling estimate (FST3.2), now at cutoff 1/b, and the
finite mass of wF. Thus Gamma is absolutely integrable in all three
variables, and (FST3.1) is an L1 identity.

This also justifies passage from the symmetrically truncated product
rule to distributions: dominated convergence applies separately to
the absolutely integrable terms just exhibited. There is no unpaid
positive concentration at the phase origin. Combining FST2 and FST3
proves that L*q is L1 and bounded below by -Cq.

## FST4. Mass identity, moments and scope

Choose m large enough to pay the first velocity moment, and test the
distributional identity by chi_R(x,v)=chi((x,v)/R). The transport
error is at most C R^(-1) integral |v|q, and stable scaling gives
||I_sigma chi_R||_infinity<=C R^(-sigma). Both tend to zero. Since
L*q is L1, this proves its integral is zero. The moment test in
(FST1.3) follows by kinetic radial integration. The spatial singularity
persists because w is bounded below on a phase neighborhood of the
origin.

The positive source S generally has a longer velocity tail than q;
there is no assertion S<=Cq. Consequently a bounded-killing
superposition theorem cannot simply be applied to (FST1.2).
A valid finite-source comparison and limiting construction would
produce an actual law from q dominating e^(-Ct)q, while preserving
ellipticity. That interface is logically separate from this lemma.

Even after that interface is paid, q is a singular phase density,
not the LSP two-anchor initial measure, and the resulting density
diagnostic gives no immutable binary tag or Holder counterexample.
