# A one-sided time modulus for fixed-metric native envelopes

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **OTM32**, version 1.
Status: auxiliary source consequence; independent review requested.
This is a modulus of the compatible envelopes, not of the original
classical solutions or their contact maps.

## 1. Exact setting and claim

Use the complete LRS32 source `receiving_constant_lower_row_contact_source.md`,
blob `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, and its actual additive
constant-row law. Fix its compatible metric b, delta, T_* on a bounded
physical time strip. The bound on A_Q and the source upper bound A are
fixed. Let K_0 be a compact center set inside a larger compact safe
center region K. Every true original contact over a neighborhood of K
must be source-valid, with a strict future buffer. In a classical native
sequence this requirement is checked at each fixed exponent before
sending its classical index to infinity, exactly as in LRS/ZBU.

Write U for any such nonnegative compatible envelope. Assume

    |sqrt U(t,z')-sqrt U(t,z)| <= sqrt Q_t(z'-z),

the existing exact metric inequality. For every finite H there are
constants C_H and h_H>0, independent of native indices and original
derivative bounds, such that for z=(x,c) in K_0,

    U(t,z)<=H,  0<h<=h_H
        => U(t+h,x+h c,c) <= U(t,z)+C_H h^(1/(1+sigma)). (OTM1)

If the same-point comparison stays in the declared compact sets, also

    U(t+h,z)<=U(t,z)+C_H h^(1/(1+sigma)).                 (OTM2)

The constants depend on the fixed metric, H, safe compact geometry,
source bound and structural stable parameters. There is no assertion
that they are uniform as the metric becomes arbitrarily sharp. Only
the upper future increment is controlled; downward time jumps are not
excluded by this source inequality alone.

## 2. A uniformly linear short-time source bound at bounded entrance

Start the actual additive q0=lambda/2 stable center law at (t,z),
and stop at the honest first exit from the safe K. Call the stopped
height-plus-residue bound S(s), as in LRS14. Its entrance is
u0=U(t,z)<=H. On a fixed short interval s<=h0, LRS15 gives

    S(s)<=B_*:=2(H+A h0)+(2 Kbar h0)^(2/sigma),

where Kbar is LRS's fixed metric constant. Substitution in the
ORIGINAL integral inequality, before its rough factor-two estimate,
therefore gives the sharper bounded-entrance estimate

    E U(t+s wedge tau,Z_(s wedge tau))
        <=S(s)<=u0+C_* s,
    C_*=A+Kbar B_*^(1-sigma/2).                         (OTM3)

All exit heights and original receiving tails are still present. No
uniform second moment of the stable process is being used.

## 3. Restrict to a small-noise event only after using the full source

Write the unrestricted additive center as

    C_s=c+L_s,
    X_s=x+s c+int_0^s L_r dr.

For 0<r<=r0 choose

    E_(h,r)={sup_(s<=h)|L_s|<=r}.

The actual stable maximal inequality gives

    P(E_(h,r))>=1-C_0 h r^(-sigma).                     (OTM4)

For small fixed h0,r0, every path in this event stays inside K,
because its spatial noise is at most h*r and K_0 has a fixed
interior buffer. Hence tau>h on E_(h,r). Its endpoint differs from
the deterministic ballistic endpoint zbar=(x+h c,c) by

    e=(int_0^h L_s ds,L_h),   sqrt Q_(t+h)(e)<=C_Q r.    (OTM5)

The time strip is bounded, so C_Q is fixed. The square-root metric
inequality and the L2 triangle inequality on the CONDITIONAL event
give, with p=P(E_(h,r)),

    sqrt U(t+h,zbar)
       <=[E(1_E U(t+h,Z_h))/p]^(1/2)+C_Q r
       <=[(u0+C_*h)/p]^(1/2)+C_Q r.                    (OTM6)

The second step drops only nonnegative parts from the already proved
full stopped source (OTM3). It does not claim the conditioned law
inherits the old generator or source.

When C_0 h r^(-sigma)<=1/2, squaring (OTM6), using u0<=H and the
fixed bound B_*, gives

    U(t+h,zbar)<=u0+C_H[h+h r^(-sigma)+r].              (OTM7)

Take r=h^(1/(1+sigma)). Every term on the right is bounded by a
constant times h^(1/(1+sigma)), proving OTM1. This exponent works
for the entire open range 0<sigma<2. It is a convenient choice,
not a claim of optimality.

Finally zbar and z differ spatially by h*c. The same square-root
metric bound has cost h*|c|/sqrt(2delta). OTM1 bounds the future
height, and c stays in a compact set. Squaring once more costs
O_H(h), proving OTM2.

## 4. Aligning two nearby recovery times

The consequence needed for an extended-potential construction is
precise. Suppose two original fields have bounded-height recovery
points (t_(i,n),z_(i,n)) tending to the SAME spacetime point, with

    h_(i,n)(t_(i,n),z_(i,n))<=H_i+o(1), i=0,1.

For any ONE fixed compatible metric, its envelope at the same
point is no larger than that original value. Apply OTM1/2 from
each time to t_n=max(t_(0,n),t_(1,n)), then use the square-root
phase estimate to align to one common center. The two envelope
heights at this SAME physical time are at most H_i+o(1).

If the original native sharp-pair/barrier inequalities forbid two
opposite true contacts of these bounded heights at kinetic distance
smaller than exp[-H_0-H_1-C], choose the fixed metric beforehand
so its terminal penalty bounds force that distance. The usual
classical and then native limits contradict simultaneous bounded
recoveries. Thus asynchronous recovery times cannot defeat that
finite-domain separation argument merely by tending to the same
time from different sides.

This implication still needs the stated original sharp barrier
inequality and appropriate common subsequences. It does not prove
epi convergence by itself, nor propagation of finiteness to an open
set or to almost every phase. In particular the source constants
at a fixed metric may be large, and the proof never sends the
metric to infinity inside its time modulus.

## 5. Remaining substantive issue

The off-contact original PDE can pass to suitable extended-valued
viscosity limits, but a theorem ruling out disjoint finite domains
has not been established here. PZG31 shows why contact-height,
contact-curvature and contact-gap bounds alone cannot replace that
step. OTM supplies a concrete recovery-time alignment mechanism;
it is not an unrestricted Holder estimate.
