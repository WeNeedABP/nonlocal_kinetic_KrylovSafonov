# Complementary envelopes on an actual short spatial interval

Date: 2026-10-26. Author: `/root/independent_route`.
Status: exact conditional calculation, author checked; no target closure.
This tests CEB's cancellation inside the new actual two-source interval
balance. It does not claim a generic obstruction to other envelope methods.

Sources read completely before this calculation:
`complementary_envelope_balance_20261025.md`, frozen
`6339e575d5943823e5b79247ecc5cf1e5691b5c3`; ASL frozen
`6573661bcf8d80b1d696c9c53fa9f27a97c617c2`; and LIF frozen
`7aa7ad468b50e64ecf99d827156fd034a5369926`.
CEB's finitely many smooth moving-face hypotheses, true contact endpoint
equations, extensions, and pointwise source qualification are retained.
In particular no essential source bound is evaluated on an arbitrary
contact without its separate version argument.

## CAI1. A bounded-curvature actual-velocity test

Normalize 0<=f<=1 on a fixed velocity interval [A,B]. Let Gamma_+ and
Gamma_- be its upper concave and lower convex envelopes, and write

    E=Gamma_+-Gamma_-,             0<=E<=1.

Use CEB's face-interpolated collisions C_+,C_-, sources H_+,H_-, and
face defects R_+,R_-. The exact complementary identity is

    T E=C_+-C_-+H_+-H_- -R_+ +R_-.

Thus the original bulk L_K f has already canceled pointwise. For a
velocity parameter V in a fixed compact interval put

    J(t,x,V)=integral_A^B (V-v)_+ E(t,x,v)dv,
    H(t,x,V)=1/2 integral_A^B (V-v)_+^2 E(t,x,v)dv.

These are bounded, and J is convex in V, with

    0<=J_VV=1_(A<V<B) E(t,x,V)<=1

in the distributional sense. Smoothing the positive part or using the
admitted smooth setting gives ordinary test versions with the same
bounds. Define the weighted quantities

    C_prod=integral_A^B (V-v)_+ [C_--C_+]dv,
    F_face=integral_A^B (V-v)_+ [R_+-R_-]dv,
    S_src=integral_A^B (V-v)_+ [H_+-H_-]dv.

Direct differentiation, with V fixed, gives

    T_V J-2 partial_x H=-C_prod-F_face+S_src.       (CAI1.1)

Indeed the difference between V and the original velocity v supplies
the second factor (V-v)_+ in the transport flux. If h is projected,
S_src=0 exactly. If |h|<=H0 pointwise at every used contact, then
|S_src|<=C H0. No sign for C_prod is asserted without the original
velocity/exterior contact hypotheses needed for that sign.

## CAI2. Actual backward two-source balance

Let two actual backward kinetic paths satisfy X_i'=-V_i and stop at
tau<=T in an ordered tube 0<=X1-X0<=l. Coordinate 1 keeps its original
increment-even kernel K1. Coordinate 0 can carry finite added resets.
The joint law may include simultaneous original common events. Put
W=V1-V0 and

    I(t,X0,X1,V)=integral_(X0)^(X1) J(t,y,V)dy,

evaluated at V=V1. With the forward physical transport D acting on
the two spatial arguments,

    integral_(X0)^(X1) T_(V1)J dy=D I-W J(t,X0,V1).

Consequently CAI1.1 yields the exact instantaneous equality

    integral_(X0)^(X1) [C_prod+F_face]dy
       -2[H(t,X1,V1)-H(t,X0,V1)]
      =-D I+W J(t,X0,V1)+integral_(X0)^(X1) S_src dy.   (CAI2.1)

Choose a fixed nonnegative bounded velocity extension of J before
integrating in y, agreeing near alive velocities. Its height, first
and second velocity derivatives are bounded by structural constants.
Hence 0<=I<=Cl and |L_(K1)I|<=Cl by centered second differences and
the stable upper bound. Since I ignores V0, every added coordinate-0
reset changes it by zero. Simultaneous original jumps act through K1.

The actual backward test identity is

    E integral_0^tau (-D I)dr
        =E I_tau-I_0-E integral_0^tau L_(K1)I dr.

Taking expectation in CAI2.1 therefore gives

    E integral_0^tau {
       integral_(X0)^(X1) [C_prod+F_face]dy
           -2[H(t,X1,V1)-H(t,X0,V1)] }dr
       <=Cl[1+(1+H0)T]+C E integral_0^tau |W|dr.   (CAI2.2)

This is a stopped actual-law identity and estimate. A restriction to
future favorable records is not silently inserted. The ordered-tube
time-mass premise must be constructed separately, as in LIF.

## CAI3. Exact outstanding term

The original variable-kernel bulk collision and a projected source
cancel, and the remaining actual test-generator cost is O(l), with
zero coordinate-0 reset-count cost. However the weighted face term
F_face remains in CAI2.1--2. It is not canceled by forming the upper
and lower complementary gaps: their faces and slope derivatives differ.
Moreover E is envelope width, so its flux H does not by itself retain
the signed low/high value distinction between the two LFD sources.

The next substantive obligation for this version is a joint estimate
or signed identity linking F_face and the endpoint width flux to the
original low/high receiving labels. Dropping F_face, assigning it a
sign, or replacing either envelope by f is not justified by CAI.
The calculation neither proves the target nor rules out a more refined
complementary current preserving this missing label information.
