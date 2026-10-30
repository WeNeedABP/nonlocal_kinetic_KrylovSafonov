# The precise scalar product term left by the full curvature reduction

Date: 2026-10-29. Author: /root/binary_current.
Status: exact algebra and an explicitly UNRESOLVED sufficient comparison
obligation. No new scalar-law theorem or target resolution is claimed.

Frozen source: TSC, binary_two_sided_sign_curvature_reduction.md,
1e1aabb824239c92006303a1ae982093520012d7, independently audited in
coupling_audit_two_sided_sign_curvature.md,
622666d763282c2a0ae34e09a65b200db2a9bc56.

The original continuous sharp field is U_alpha. All expectations below
are under TSC's ONE auxiliary controlled law Q_alpha, whose actual
predictable even row k lies in the fixed widened stable interval.
This is not the pre-control original law P, and not a scalar law.

## SPO1. Inputs on this same controlled law

Write nu(dw)=|w|^(-d-sigma)dw and delta_w U=U(z+w)-U(z), with vertical
increments understood. TSC gives

    E int_0^T int |D_w U|nu(dw)dt <= C alpha,
    E int_0^T int |delta_w U|^2 k_t(w)nu(dw)dt <= C alpha,
    sup_(t<=T) E|U(t,Z_t)-I| <= C alpha,                 (SPO1.1)

where D_w U=delta_w U+delta_(-w)U and I is the original initial bit.
The exact field decomposition is

    U(t,Z_t)=Mtilde_t-e_I A_t,       e_I=1-2I,
    A increasing and continuous,
    EA_T<=C alpha,       EA_T^2<=C alpha.               (SPO1.2)

Mtilde is a true square-integrable martingale and has exactly the
jumps delta_w U. A possible continuous martingale part is retained.
The full decreasing field source in SPO1.2 must not be discarded.

Fix a scalar constant c>0 in a bounded structural interval and put
D=L_k-L_c. More generally the algebra holds for any bounded even
comparison row, but only a fixed scalar has the free kinetic comparison
used in SPO4. Let phi(t,x,v) be a bounded smooth test with enough bounded
phase derivatives that

    sup_(t,z) int |D_w phi(t,z)|nu(dw)<infinity,
    sup_(t,z) int |delta_w phi(t,z)|^2nu(dw)<infinity.

A compact smooth time-dependent phase test is sufficient. Constants
below may depend on this FIXED test and T, but not on alpha.

## SPO2. Exact product algebra and the three estimates

At dt times Q_alpha-almost every point, paired operator differences
are absolutely defined on U and U phi. Indeed SPO1.1 gives integrability
of D_w U and the energy of delta_w U; the smooth test pays the other
terms. Even pairing gives the exact identity

    D(U phi)
       =phi D U + U D phi
                    +int delta_w U delta_w phi (k_t(w)-c)nu(dw).
                                                               (SPO2.1)

There is no factor 1/2 in the last displayed raw-increment cross term.
To check it, first expand the raw product increment on a finite even
annulus; pairing its two cross terms gives exactly the displayed
integral. Exhaustion is justified by the absolute bounds just stated.

The first term satisfies

    E int_0^T |phi D U|dt <= C_phi alpha.               (SPO2.2)

This is precisely TSC's absolute-curvature action payment. The cross
term satisfies

    E int_0^T int |delta_w U delta_w phi| |k_t(w)-c|
                                      nu(dw)dt <= C_phi sqrt(alpha).
                                                               (SPO2.3)

Use Cauchy--Schwarz with the actual k-weighted energy. Its second
factor is bounded by the smooth-test energy times the fixed stable
bounds, including the positive lower bound on k. This estimate covers
all small and large marks and requires no finite first variation of
the velocity noise.

The middle term is different. Since D phi is uniformly bounded,

    E int_0^T U D phi dt
       =E int_0^T I D phi dt+O_phi(alpha).              (SPO2.4)

Thus

    E int_0^T D(U phi)dt
       =E int_0^T I(L_k-L_c)phi dt+O_phi(sqrt(alpha)).   (SPO2.5)

The right-hand main term is the TAGGED uncolored forward-generator
defect on the fixed smooth test. It has not been paid by the full
profile curvature. It can remain order one under the presently
available bounds.

The identical statements hold for 1-U and 1-I. This keeps both
initial tags, rather than inferring a two-tag conclusion from a
single colored identity.

## SPO3. Retaining the field source does not cancel that middle term

For i in {0,1}, put

    U_i=(1-i)+(2i-1)U,       I_i=1_(I=i).

Then E|U_i-I_i|<=C alpha. The exact product semimartingale identity on
the SAME Q_alpha law is

    d(U_i phi)(t,Z_t)
      = martingale
        +[U_i(partial_t+v.grad_x+L_k)phi
                         +Gamma_k(U_i,phi)]dt
        -(2i-1)e_I phi dA,                              (SPO3.1)

where Gamma_k is the raw jump cross integral. There is no continuous
cross covariance with phi: the velocity process has no continuous
martingale covariance, whereas its position and the explicit time
coordinate have finite variation. Any continuous part of Mtilde is
therefore harmless for this particular product.

The source term in SPO3.1 has expected absolute value at most
||phi||infinity EA_T=O_phi(alpha). Replacing L_k by L_c in the test
part and using SPO2.1 rewrites its finite-variation terms as

    U_i(partial_t+v.grad_x+L_c)phi dt
      +D(U_i phi)dt
      -phi D U_i dt
      +Gamma_c(U_i,phi)dt
      -(2i-1)e_I phi dA.                                (SPO3.2)

The last three terms are paid by O_phi(alpha), O_phi(sqrt(alpha))
and O_phi(alpha), respectively. The remaining term is
D(U_i phi), equivalently the tagged defect
I_i(L_k-L_c)phi up to O_phi(sqrt(alpha)).

This calculation identifies the exact obstruction to moving a scalar
generator through a product. Replacing D(U_i phi) by zero would assume
the desired forward-law comparison. The fact that D U_i is small
on the occupied original field does not justify it.

No pointwise transport derivative of the continuous limiting U is
introduced in SPO3.1--2. The full field semimartingale and its source
supply that interface. In particular these formulas do not assert
that the original continuous U already solves a scalar PDE.

## SPO4. A concrete sufficient comparison obligation

A target-closing scalar route would prove, along the TSC sharp family,
for one fixed c>0 and EVERY fixed smooth compact phase/time test phi,

    E_(Q_alpha) int_0^T I_i(L_(k^alpha)-L_c)phi dt ->0
                    for BOTH i=0,1.                    (SPO4.1)

Equivalently, by SPO2, it would suffice to pay
E int D(U_i phi)dt. This is a signed weak forward-generator obligation,
not a request to bound every arbitrary row norm or to replace the
actual path law by an unproved scalar realization.

Here is why this particular obligation would close the remaining
sharp-family contradiction. TSC's supermartingale
Y=I+e_I U and its O(alpha) maximal overshoot imply the same bounded
stopping-time deficit O(alpha) needed in the capped original-receiver
argument: E clip_[0,1](Y_tau)<=E Y0+E O_*<=C alpha.
Together with the retained sharp field, original actual receiver
channel and O(alpha) clipped source, the OLU spatial-classifier
passage is available for this auxiliary family with its fixed widened
bounds. It yields a subsequential actual limit with nontrivial
immutable spatial tag I=chi(t,X_t).

The exact tagged martingale problem for Q_alpha, tested with a fixed
smooth phi, and SPO4.1 would make each limiting tagged marginal solve
the SAME free scalar kinetic forward equation. Passing fixed smooth
tests and their time boundary terms uses the usual stable tightness
and moment localization, not a field-dependent test limit. The
initial tagged laws are the two spatial anchors with their common
compact velocity law.

The free kinetic stable equation has its ordinary unique convolution
solution, with a strictly positive phase density at every positive
time. Each nonzero initial tagged mass consequently has a positive
spatial density everywhere at those times. Two such spatial
occupations cannot be carried by the disjoint sets chi=0 and chi=1.
This is the contradiction that SPO4.1 would supply.

SPO4.1 is UNPROVED. It is stronger than TSC's one-field scalar action
bound, and the preceding derivation isolates exactly where that
extra information is needed. All original/new-law distinctions and
the decreasing source remain explicit. Neither the bounded test
cross payment nor the full diagonal live-posterior cross estimate
identifies this tagged forward-generator defect with zero.
