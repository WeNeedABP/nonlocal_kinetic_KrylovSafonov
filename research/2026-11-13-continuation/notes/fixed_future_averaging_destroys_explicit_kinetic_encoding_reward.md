# Fixed future averaging destroys the explicit kinetic encoding reward

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **KEF**, version 1.
Status: proved auxiliary scope check for KEC; independent audit requested.
No general native current estimate or target resolution is claimed.

Exact dependency: KEC v2 6ed6d26b89f73dc75b5c90474d4dc2bba45447f2,
notes/product_born_kinetic_encoding_and_short_harmonic_calibration.md.
KEC v1's independently audited core is unchanged in that version.

KEC gives a real short-interval risk gap with small harmonic energy.
Its terminal reward horizon shrinks. For sigma>1 its spatial future-
integral variant also has a shrinking, increasingly tall reward window.
This note checks that this limitation is substantive for the explicit
example: the SAME sinusoidal spatial decoder, averaged against any
uniformly bounded deterministic future time weight, has bit error
tending to one half under the SAME Student-natural law.

## 1. Exact velocity-period coupling

Use KEC's full original row
q_e(v)=q_0[1+delta cos(v/e)], fixed Student initial density eta,
and P_e=2pi e. The row is P_e-periodic in velocity. On the original
law there is an exact coupling
\[
 V_r^{\zeta+nP_e}=V_r^\zeta+nP_e,\qquad
 X_h^{\zeta+nP_e}-X_0
       =\int_0^hV_r^\zeta dr+nP_e h.                    \tag{KEF1}
\]
For example start the same symmetric stable path at the two velocities.
Their bounded time changes are identical by periodicity. This proves
the coupling with all small and large marks present.

For the original product law this already implies oscillatory
cancellation after splitting the initial velocity integral into cells.
The following argument retains the exact Student-natural density too.

Write s(v)=<v>^{-(1+sigma)} and
\[
 {\cal W}(v)=L_\sigma s(v)/s(v).
\]
Then
\[
 \|{\cal W}\|_\infty+\|{\cal W}'\|_\infty\le C.           \tag{KEF2}
\]
The bound for W is the paired-small/Student-convolution calculation
in KEC. For its derivative, L_sigma commutes with differentiation
on this smooth decaying function. The first three derivatives of s
are bounded in absolute value by C s. Pairing the small marks and
using local comparability gives |L_sigma s'|<=C s. The full large
part has the same bound because |s'|<=C s and s*s<=C s.
Differentiating the quotient proves KEF2. No derivative of q_e is used.

The natural product start is eta s/a_S and its path density relative
to the original product start eta is exactly
\[
 {s(V_h)\over a_S}
  \exp[-\int_0^h q_e(V_r){\cal W}(V_r)dr].              \tag{KEF3}
\]

## 2. Uniform characteristic-function cancellation

For a fixed physical h in [0,H], define
\[
 \chi_e(h)=E^S\exp\!\left[
           {i(X_h-X_0)\over T e}\right].
\]
There is a constant independent of e and h such that
\[
 \boxed{\quad
 |\chi_e(h)|
   \le C\min\!\left(1,{e\over|\sin(\pi h/T)|}\right).
 \quad}                                                  \tag{KEF4}
\]
At resonant times h/T in the integers the right side is read as C;
the elementary probability bound |chi|<=1 is always available.

To prove this, use KEF3 and split the original starting velocity as
v=ζ+nP_e, 0<=ζ<P_e. Conditional on the original path starting at ζ,
the n-th weight is
\[
 A_n=\eta(\zeta+nP_e)s(V_h^\zeta+nP_e)
 \exp\!\left[-\int_0^h q_e(V_r^\zeta)
                   {\cal W}(V_r^\zeta+nP_e)dr\right].
\]
The q_e factor in the exponent does not change with n by periodicity.
The oscillatory phase supplied by KEF1 is
exp(i2pi n h/T), times a path-dependent factor of modulus one.

Interpolate the displayed weights by replacing nP_e with a real x,
while keeping q_e(V_r^\zeta) fixed inside that interpolation. The
interpolation agrees with the TRUE weights at every integer cell.
By bounded logarithmic derivatives of eta and s and by KEF2,
\[
 |A'(x)|\le C_H A(x)\le C_H\eta(\zeta+x),\qquad
 \int_{\mathbb R}|A'(x)|dx\le C_H.
\]
Consequently sum_n |A_(n+1)-A_n|<=C_H, uniformly in the entire
path and ζ. Also A_n tends to zero at both ends. Discrete summation
by parts therefore gives
\[
 \left|\sum_n A_n e^{i2pi n h/T}\right|
 \le {C_H\over|1-e^{i2pi h/T}|}.
\]
Finally integrate ζ over an interval of length P_e and average over
the original paths. This gives C_H e/|sin(pi h/T)|. Combining it
with |chi|<=1 proves KEF4.

The intermediate interpolation is only a numerical interpolation of
the exact cell weights. It does not change the coefficient or replace
a natural path by a shifted natural path. The shift coupling is used
on the original law, and its full natural likelihood is retained.

## 3. A fixed bounded spatial reward cannot retain the bit in this example

Keep KEC's two product-born positions X_0=pi T e I and its sinusoidal
spatial decoder
\[
 \theta_e(x)={1-\cos(x/(T e))\over2}.
\]
Let a_e(h)>=0 be any deterministic weights supported in one fixed
[0,H], with integral one and a UNIFORM upper bound ||a_e||_infty<=C_a.
They may otherwise depend on e. Set
\[
 Y_e^a=\int_0^H a_e(h)\theta_e(X_h)\,dh.                 \tag{KEF5}
\]
Because the coefficient and natural ground depend only on velocity,
the law of X_h-X_0 is the same for both colors. The two initial
phases differ by pi. The binary absolute error is therefore exactly
\[
 E^S|Y_e^a-I|
   ={1\over2}-{1\over2}\int_0^H a_e(h)
                         \operatorname{Re}\chi_e(h)\,dh.          \tag{KEF6}
\]
This uses affinity of |y-I| for y in [0,1] and I in {0,1}; no
Jensen loss or unproved posterior identification is involved.

There are only finitely many zeros of sin(pi h/T) on [0,H].
Splitting off O(e) neighborhoods of them and integrating their
reciprocal distance outside gives
\[
 \int_0^H\min(1,e/|\sin(\pi h/T)|)\,dh
       \le C e[1+|\log e|].
\]
Thus
\[
 \boxed{\quad
 E^S|Y_e^a-I|={1\over2}+O(e[1+|\log e|]).
 \quad}                                                  \tag{KEF7}
\]
In particular this family does not have small NLA-type future-reward
fidelity when the averaging weight stays uniformly bounded. A
fixed positive gap from the present interval is more than enough,
but is not even necessary for this conclusion.

The increasingly tall weights used in KEC6a violate the uniform
bound in KEF5. Their shrinking window is therefore a mathematically
essential feature of that calibration, not a detail that can be
replaced without further proof.

## Scope

KEF7 concerns the explicit periodic velocity coefficient and the
explicit sinusoidal spatial decoder of KEC. It is not a theorem about
arbitrary native profiles or all bounded spatial rewards. It neither
pays the BTR-H covariance for NLA nor rules out a different native
obstruction. It proves that the displayed KEC mechanism itself does
not supply a counterexample to NLA's fixed bounded future averaging,
even though its short-interval posterior risk gap is real.
