# Legendre entropy on the actual short interval between two paths

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
The interval idea was suggested by `/root/independent_route`; the
moving-boundary and stopped-generator calculation below was reconstructed
independently. Status: exact smooth conditional auxiliary lemma,
author checked; independent review requested. No target closure.

Use ASL1--3 of `actual_source_legendre_entropy_20261026.md`, frozen
`6573661bcf8d80b1d696c9c53fa9f27a97c617c2`, including its explicit
backward-path addendum ASL3b. In particular E is convex
in its velocity parameter, C is its spatial entropy flux, the dual
boundary term vanishes under the stated additional hypotheses, and

    P(t,x,V)<=2R Q_0+T_V E(t,x,V)-partial_x C(t,x,V),
    P>=0.                                        (LIF1.1)

All dual-face and genuine-contact qualifications from ASL remain.

## LIF1. Two actual moving boundaries

Let two actual forward kinetic paths have X_i'=V_i, and stop at tau<=T
so that before and at the stop

    0<=X_1-X_0<=l,

with admitted source margins. Coordinate 0 may have arbitrary finite
added velocity resets. Coordinate 1 must retain its original
increment-even velocity generator K_1 under the actual joint law.
The laws need not be independent and may have simultaneous original
common jumps. Put W=V_1-V_0 and define

    I(t,X_0,X_1,V)=integral_(X_0)^(X_1) E(t,y,V)dy.

Then 0<=I<=C l and I_VV>=0 on the ordered tube. Evaluate it at V=V_1.
The continuous transport part of its actual joint generator is

    D I = partial_t I+V_0 partial_(X_0)I
                              +V_1 partial_(X_1)I,

and direct differentiation gives

    integral_(X_0)^(X_1) T_(V_1) E(t,y,V_1)dy
                   = D I-W E(t,X_0,V_1).          (LIF1.2)

Thus integration of LIF1.1 yields

    C(t,X_1,V_1)-C(t,X_0,V_1)
       +integral_(X_0)^(X_1) P(t,y,V_1)dy
       <=2R Q_0 l+D I-W E(t,X_0,V_1).             (LIF1.3)

The boundary relative-velocity term has its displayed sign; it is not
zero merely because the two positions are close.

## LIF2. Actual original noise pays the entropy transport

The test I is independent of V_0. Every added coordinate-0 reset
therefore changes it by exactly zero. Coordinate-1 original jumps,
including simultaneous common events, have test generator L_(K_1) I.
There is no added-tag-count cost in this calculation.

For bounded retained jumps, convexity gives L_(K_1) I>=0. For full
stable tails, extend I nonnegatively and boundedly in V outside a fixed larger interval,
as in ASL3, with the extension performed at the E level before the
spatial integration. Then I remains unchanged on the alive velocity
neighborhood and

    L_(K_1) I>=-C l.

The factor l is retained because every extended I value is bounded
by C|X_1-X_0|, and only a separated receiving tail can contribute
negatively. The actual terminal extended value is retained at an
exit jump.

The exact stopped formula and LIF1.3 now imply

    E integral_0^tau [C(r,X_1,V_1)-C(r,X_0,V_1)
                 +integral_(X_0)^(X_1) P(r,y,V_1)dy]dr
       <= C l[1+(1+Q_0)T]
                          +C E integral_0^tau |W_r|dr.       (LIF2.1)

Indeed E integral D I=E I_tau-I_0-E integral L_(K_1)I,
and I_0>=0, I_tau<=C l. The bounded entropy E controls the last
moving-boundary term by C integral |W|. This is an actual-law
statement with a common stop, not an optional identity after
restriction to a favorable future event.

For the actual BACKWARD physical-time law, X_i'=-V_i and physical
time decreases at rate one. Keep D, T and the original contact
inequality in physical variables as above. The actual generator is
-D+L_(K_1), so

    E integral D I=I_0-E I_tau+E integral L_(K_1)I.

The sign of the collision term changes. ASL2.1 also supplies the
uniform bound E_VV<=p_+-p_-. After the fixed nonnegative bounded velocity
extension, both its height and velocity second derivatives are
uniformly bounded; therefore |L_(K_1)I|<=C l, not just its lower
bound. Since I_0<=C l and I_tau>=0, the SAME upper estimate LIF2.1
follows for the actual backward law. This version pays an O(lT)
collision cost and does not invoke a favorable collision sign after
time reflection. Added coordinate-0 events still have zero effect
on I. Thus the physical PDE contact inequality is not reversed or
silently replaced in the application.

The ordered tube can be imposed by stopping at its first boundary
exit because positions are continuous. A positive-duration or
positive-mass comparison inside such an ORDERED tube is a separate
geometric premise: the existing absolute-distance FWP event alone
does not prove it. A mere restriction to future good-noise paths is
not a substitute for the stopped identity above.

## LIF3. What a flux contrast would need to provide

If the left side's C difference were known to be bounded below by
a fixed positive constant on a fixed positive-mass actual time
record, and the relative-velocity integral were sufficiently small,
LIF2.1 would give the desired contradiction as l tends to zero.
The nonnegative bulk production can be retained. This identifies
a concrete flux-contrast interface that does not require spatial
translation regularity of the observation law.

That contrast has NOT been derived from LFD's full fiber means.
The exact formula below explains why an upper velocity envelope
requires additional information at the low-fiber endpoint.

Suppose, for this calculation only, that a smooth concave velocity
envelope Gamma on [-R,R] has Gamma(-R)=0, that the dual endpoint
p_+=P_+ lies in its fixed affine outer branch F=R p, and that its
dual slope passes through -V. A change of variables q=-v followed
by two integrations by parts gives

    C(t,x,V)=(R+V)^3 P_+/6
                     -integral_(-R)^V (V-v)Gamma(t,x,v)dv.    (LIF3.1)

The endpoint-slope terms cancel between the curved dual part and
its outer affine part. Thus C decreases when Gamma increases.
High receiving-fiber values force a large upper concave majorant;
small receiving-fiber L1 values alone do not force that majorant
to be small. The contact-production estimate would need to control
the latter excess, rather than silently identifying Gamma with the
original function. No new generic counterexample is asserted here.

## LIF4. Remaining interfaces

The exact gains are the O(l) entropy storage/tail cost, the absence
of a coordinate-0 reset-count cost, and the explicit relative-velocity
boundary error. To obtain a usable signed spatial comparison one
still needs all of: an appropriate original-PDE inequality through
dual faces and dual boundaries; a flux that detects the LFD low/high
fiber contrast; and an admitted ordered-tube or equivalent signed
stopping construction with sufficient time mass. LIF2.1 itself is
only the smooth conditional balance, with these obligations explicit.
