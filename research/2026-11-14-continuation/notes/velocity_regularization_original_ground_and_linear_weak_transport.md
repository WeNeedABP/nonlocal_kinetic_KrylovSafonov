# Velocity regularization has original-ground work and linear weak transport

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **VWT**, version 1.
Status: positive auxiliary estimates; independent audit requested.
The transport conclusion is the exact tested current defined below,
not an absolute transport derivative or a new occupation comparison.

## 1. Same field, same law, and the scale function

Use VSC/VSR's fixed native ground g, Student convolution P_l, and

    g_l=P_lg,       f=F_l=P_l(gF)/g_l,       0<l<=L<infinity.

Here F is the SAME prereward NGB limiting envelope, 0<=F<=1. The
original population and its immutable binary label I remain unchanged.
Write A_l=A_(g_l)f and m(v)=min(f(v),1-f(v)). Set

    k_sigma(l)=1                              if 0<sigma<1,
    k_sigma(l)=1+log_+(1/l)                    if sigma=1,
    k_sigma(l)=1+l^(1-sigma)                   if 1<sigma<2.

Constants may depend on fixed L and the structural parameters. They
do not depend on l, on the classical native index, or on derivatives
of the original row. All rows below are frozen at their actual sender;
q(w)=q(-w) and 0<=q<=Lambda. The lower row bound is only needed in
the inherited native estimates, not in the pointwise proofs below.

VSR gives

    c_L g<=g_l<=C_L g,
    |D_v^k f|<=C_k l^(-k)m,
    A_l<=C_L A_gF.                                      (VWT1)

Both g and g_l have uniformly bounded relative derivatives. In
particular R=g/g_l is bounded above and below, and

    |R(v+w)/R(v)-1|<=C_L min(|w|,1).                    (VWT2)

## 2. A complete weighted first-increment estimate

The central pointwise estimate is

    B_l(v):=int [g_l(v+w)/g_l(v)] min(|w|,1)
                         |f(v+w)-f(v)|nu(dw)
          <= C_L A_l(v)+C_L k_sigma(l)m(v).              (VWT3)

Proof. Put rho=min(l,1), and choose i in {0,1} so that
f_i=f when i=0 and f_i=1-f when i=1 satisfies f_i(v)=m(v).
The relative derivative estimate for f_i implies, along |w|<=rho,

    f_i(v+theta w)<=exp(C|w|/l)f_i(v),
    |f(v+w)-f(v)|<=C l^(-1)|w|m(v).

These assertions follow by the elementary differential inequality
|grad f_i|<=C l^(-1)f_i; they remain valid when f_i(v)=0 by continuity
and Gronwall. The bounded relative derivatives of g_l therefore give

    int_(|w|<=rho) [...] <=C_L l^(-1)rho^(2-sigma)m(v).

For the complementary marks use the exact scalar inequality

    |f_i(v+w)-m| <= f_i(v+w)-m+2m.

The weight a(w)=min(|w|,1)1_(|w|>rho) is nonnegative and even.
Pairing its signed increment gives

    int a(w)[g_l(v+w)/g_l(v)]|Delta_w f|nu(dw)
       <=(1/2)int a(w)D_(g_l)f_i(v,w)nu(dw)
          +2m int a(w)[g_l(v+w)/g_l(v)]nu(dw)
       <=(1/2)A_l
          +C_L m[1+int_rho^1 r^(-sigma)dr].

The last unit-tail term uses the COMPLETE bounded natural receiving
rate of g_l. All large receiving velocities are retained. The displayed
integral is absent if rho=1. Combining the two regions gives VWT3 and
the three explicit forms of k_sigma. In particular its constant stays
uniform as l decreases when sigma<1; at sigma=1 only a logarithm is
lost in this first-increment estimate.

## 3. Returning to the original natural ground

Let Q_g(w)=q(w)g(v+w)/g(v), and define Q_l with g_l in its place.
The exact ground-change identity is

    L_(Q_g)f-L_(Q_l)f
       =int q(w)[g_l(v+w)/g_l(v)]
                   [R(v+w)/R(v)-1]Delta_w f nu(dw).      (VWT4)

The right side is absolutely integrable by VWT2--3. It is the actual
product of two increments; it is not a comparison of the absolute
values of two centered second differences. Since q is increment-even,

    |L_(Q_l)f|<= (Lambda/2) A_l.

Consequently the ORIGINAL-ground action satisfies

    |L_(Q_g)f|<=C_L A_l+C_L k_sigma(l)m.                  (VWT5)

For every bounded function phi whose velocity sections are globally
Lipschitz, the mixed full jump bracket satisfies

    int Q_g(w)|Delta_w phi| |Delta_w f|nu(dw)
      <=C_L (||phi||_infty+Lip_v phi)
                          [A_l+k_sigma(l)m].             (VWT6)

Indeed |Delta phi|<=C(||phi||_infty+Lip_v phi)min(|w|,1)
and Q_g<=C_L Lambda g_l(v+w)/g_l(v). No derivative of q occurs.
VWT6 bounds the integral of the absolute product, so it is stronger
than merely bounding the signed mixed bracket.

The full physical square has the separate bound

    Gamma_(Q_g)f<=C_L A_l+C_L(1+l^(-sigma))m.             (VWT7)

For |w|<=rho use |Delta f|<=C l^(-1)|w|m, which gives
C_L l^(-2)rho^(2-sigma)m^2. For |w|>rho use
(Delta f)^2<=|Delta f| and repeat the even pairing from VWT3 with
a(w)=1_(|w|>rho). The rate of this outer natural channel is at most
C_L(1+rho^(-sigma)). The result is VWT7, using m^2<=m.
The proof includes every physical mark, including the outer tail.

## 4. Native ordinary-time and literal source budgets

VSR9--10 and ground comparability imply, on the SAME original weighted
population or, equivalently through NLA's bounded potential conversion,
on the SAME natural population N_t,

    int E_(N_t)[|f-I|+A_l]dt <=C_L d_j.                  (VWT8)

Thus VWT5--7 give

    int E_(N_t)|L_(Q_g)f|dt <=C_L k_sigma(l)d_j,
    int E_(N_t)Gamma_(Q_g)f dt <=C_L(1+l^(-sigma))d_j.    (VWT9)

The mixed bracket in VWT6 is bounded after time integration by
C_(L,phi)k_sigma(l)d_j. This is LINEAR in the native error. The usual
Cauchy--Schwarz square-root loss is unnecessary for this regularized
field and these fixed velocity-Lipschitz tests.

The literal source value also has a linear bound. At an original
product birth let its spatial/color source be m_s(dx,di), with velocity
receiver r_0=r, as required by NGB1. Binary affinity and evenness of
P_l give exactly

    int r_0(v)g_l(v)|f(v)-i|dv
       =int g(w)|F(w)-i| P_l r_0(w)dw
       <=C_L int r_0(w)g(w)|F(w)-i|dw.                  (VWT10)

The final comparison is the complete Student convolution bound
P_l r_0<=C_L r_0. Comparing g with g_l converts the left side into the
actual original natural source weight r_0g, up to C_L. Integrating
the literal source therefore gives

    int |f-I| dB <=C_L d_j,                              (VWT11)

where B is the actual natural first-source measure. No instantaneous
receiving-curvature estimate has been assumed. NGB's initial value
estimate under that source is the input to VWT10--11.

## 5. A linear fixed-test weak transport current

The limiting NGB envelope F is not asserted classical. Accordingly no
pointwise transport derivative is assigned to f. The following tested
current is nevertheless well defined and paid.

Fix a smooth test phi(t,x,v), compactly supported inside the prereward
time strip, with bounded (T+L_(Q_g))phi, bounded phi, and bounded velocity
Lipschitz constant. It may vary with physical time. Let f_e be an ordinary
positive mollification of f in (t,x), at fixed native index and fixed l.
It is smooth in (t,x,v), remains between 0 and 1, and retains uniform
velocity derivative bounds. Use compact interior supports so that this
mollification does not change a physical time face.

Apply the actual source forward identity to phi(f_e-I). The binary
label is immutable and has no velocity increments. The exact product
formula, with the full canonical natural generator, is

    int E_(N_t) phi T f_e dt
      =-int E_(N_t)(f_e-I)(T+L_(Q_g))phi dt
       -int E_(N_t)phi L_(Q_g)f_e dt
       -int E_(N_t)Gamma_(Q_g)(phi,f_e)dt
       -int phi(f_e-I)dB.                                (VWT12)

There are no time endpoints because of the test support. If endpoints
are retained, their exact additional term is
[E_(N_t)phi(f_e-I)] at the two endpoints, with final minus initial.

At fixed native index, f and all its velocity derivatives are continuous
on phase compacts: this follows from NGB's fixed-index continuity, the
positive Student convolution, and its integrable differentiated kernels.
The positive t,x mollification therefore converges locally uniformly
with these velocity derivatives. Small marks are dominated by their
uniform paired O(|w|^2) bounds; the full large natural rate is bounded.
The right side of VWT12 converges, including the actual source face.
This defines the left current

    J_l(phi):=lim_(e->0) int E_(N_t)phi T f_e dt,

independently of the chosen positive approximate identity. Applying
VWT6, VWT8--11 to its limiting right side proves

    |J_l(phi)|<=C_(L,phi) k_sigma(l)d_j.                 (VWT13)

The limit is taken at each fixed native index before using its uniform
bound. No transfer of a time or space mollifier to a varying occupation
measure is used. This also explains precisely why VWT13 is a tested
transport current and is not an assertion that |T f| has a small
ordinary-time integral.

For f^2 the same construction is valid, using
L_(Q_g)(f^2)=2f L_(Q_g)f+Gamma_(Q_g)f,
|f^2-I|<=2|f-I|, and
|Delta(f^2)|<=2|Delta f|. Its analogous bound is
C_(L,phi)(1+l^(-sigma))d_j, with the same literal source and all faces.

## 6. What this changes, and what it leaves open

At each fixed positive velocity scale, a SAME native field now has
linear value, original-ground collision, full bracket, literal birth,
and fixed-smooth-test transport budgets. The mixed jump term and the
first transport current even have the explicit mild scale loss above.
These are usable inputs for an actual Palm or posterior calculation.

The result still does not pay P_l[g A_gF] at the instantaneous receiver,
an absolute norm of T f, a spatial derivative, or work on a free or
constant-reference kinetic future. VWT13's test constant retains the
transport derivative and velocity regularity of phi. A test whose
derivatives grow with an observation floor, age, or native index needs
its own estimate. Product-source descendants do not become ordinary
occupation at zero age merely because f is velocity-smooth.

The unrestricted target and the native communication/covariance gate
remain unresolved.

## Exact dependencies and provenance

- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`.
- VSR v1, `287c446373a1c18052956a1c3f581ec515f55706`.
- Their independent audit AVR v1,
  `9f55c897dfa6bff6e937a3fa4fa726aff8ea324a`.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.

The literal source convolution identity VWT10 was independently
suggested by /root/repo_setup during the derivation. The weighted
first-increment proof, explicit scale loss, original-ground conversion,
and tested transport ledger are proved here.

