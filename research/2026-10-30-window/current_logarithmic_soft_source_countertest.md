# A positive terminal bump forces logarithmic soft-scalarization source growth

Date: 2026-10-30. Author: /root/sharp_current.
Status: complete auxiliary construction, author reconstructed; independent
audit requested. This strengthens RSG's growth countertest. It has NO
ancient two-anchor sharp field and is NOT a counterexample to the target.

## LSG1. The precise conclusion

Fix 0<sigma<2, 0<lambda<Lambda and T>0 in d=1. Put
b=lambda, m=(lambda+Lambda)/2 and a=Lambda/2. There is a sequence
alpha->0 of smooth bounded fields U_alpha on [0,T] x R_x x R_v,
constant in x, with the following properties.

- Under the original additive b-stable kinetic law, with X0=0 and
  V0 uniform on [-pi,pi], U_alpha(t,Z_t) is a true bounded martingale.
- The sole tag is I=0. One has 0<=U_alpha<=1, initial and all-time
  original mean deficit O(alpha), zero overshoot, and global same-time
  alpha-Holder seminorm at most one in the MRP kinetic metric.
- Original jump energy is O(alpha). An actual hard-sign law with
  full O(alpha) absolute curvature is available for the SAME field,
  by the exact TSC construction.
- Choose the CER soft threshold L_alpha=alpha^(-8). Its exact actual
  soft-row law exists, is uniformly close to the scalar rate m,
  and still has O(alpha) quadratic jump energy. Nevertheless,

      E_soft TV(source of U_alpha;[0,T])
           >=c alpha log L_alpha,                           (LSG1.1)

  and its full absolute velocity-curvature integral has the same lower
  order. All constants are structural or depend on the fixed bump below.

Thus a universal bound alpha B(L) with B(L)=o(log L) for TOTAL SOURCE
VARIATION or ABSOLUTE CURVATURE cannot be deduced from those partial
martingale/range/modulus/energy inputs, even when the soft row itself
converges uniformly to a scalar at a polynomial rate.

This does not refute a signed source estimate, an optional-stopping
deficit estimate, or an estimate using the missing ancient unit-height
two-spatial-anchor structure. The distinction is essential for the
research question.

## LSG2. The positive smooth bump and its exact sharp modulus

Choose an even nonzero phi in C_c^infinity((-1,1)) with 0<=phi<=1 and
phi(0)=1. Fix C_phi>=max(1,||phi'||_infinity). For 0<r<<1 put

    alpha=r,
    A_r=(r/C_phi)^r,
    g_r(v)=A_r sum_(k in Z) phi((v-2pi k)/r).           (LSG2.1)

The supports are disjoint. Hence 0<=g_r<=A_r<=1, A_r->1, and

    |g_r(v)-g_r(v')|
       <=A_r min(1,(C_phi/r)|v-v'|)
       <=A_r(C_phi/r)^alpha |v-v'|^alpha
       =|v-v'|^alpha.                                  (LSG2.2)

Define, with the additive stable semigroup P_s^b,

    U_alpha(t,x,v)=P_(T-t)^b g_r(v),       0<=t<=T.     (LSG2.3)

Convolution preserves (LSG2.2), so the global kinetic same-time
alpha-Holder bound follows because U is independent of x.
The field is smooth up to the finite terminal time, takes values in
[0,A_r], and satisfies partial_t U+b L0 U=0, where

    L0 exp(i n v)=-c_sigma |n|^sigma exp(i n v).

Starting the real velocity from one uniform period makes its periodic
projection Haar at every time. With normalized Haar measure,

    mu_r=int g_r(v)dv/(2pi)
        =(A_r r/(2pi))int phi,
    c r<=mu_r<=C r                                      (LSG2.4)

for small r. The original mean deficit is exactly mu_r at every time.
Its martingale bracket is at most E g_r(V_T)^2<=C r, so the original
jump-energy budget is O(alpha). Initial phase beta moments are fixed
for every beta<min(1,sigma).

The field has one near-zero mean branch, not two initial anchors.
The high terminal bump is in velocity. It does not provide the DSC
unit gap at two distinct spatial anchors at initial time, and the
finite terminal problem does not provide an ancient MRP profile.

## LSG3. A logarithmic L1 generator budget from separated Fourier scales

The periodic Fourier coefficients are

    ghat_r(n)=(A_r r/(2pi)) phihat(nr),

where phihat uses the ordinary real-line Fourier transform. Continuity
and phihat(0)>0 give constants zeta,c0>0 such that

    ghat_r(n)>=c0 A_r r   whenever |n|r<=zeta.          (LSG3.1)

Choose an integer B>=2 with B^sigma>2, and a fixed integer J so large
that 2/(b c_sigma B^((J+1)sigma))<T. Set n_j=B^(J+j), and retain
1<=j<=N_r with n_j r<=zeta. Then

    N_r>=c_B log(1/r)-C_B,

and the intervals

    I_j=[(b c_sigma n_j^sigma)^(-1),
                         2(b c_sigma n_j^sigma)^(-1)]

are disjoint subsets of (0,T). At s in I_j, the n_j Fourier coefficient
of L0 P_s^b g_r has absolute value at least

    c_sigma n_j^sigma e^(-2) c0 A_r r.

A Fourier coefficient is bounded by the L1 norm, so integration on
I_j and summation prove

    integral_0^T ||L0 P_s^b g_r||_L1(Haar) ds
                  >=c A_r r N_r
                  >=c r log(1/r)                       (LSG3.2)

for sufficiently small r.

The following uniform Wiener bounds will pay the change of law:

    sum_n |ghat_r(n)| <= C A_r,
    sum_n |n|^sigma |ghat_r(n)| <= C A_r r^(-sigma).
                                                               (LSG3.3)

They follow from
|phihat(q)|<=C_M(1+|q|)^(-M), choosing M>sigma+1 and comparing the
Riemann sum at mesh r with its convergent integral. The same bounds
hold for P_s^b g_r, uniformly in s>=0, because its Fourier multiplier
has absolute value at most one.

Also

    |D_w U_alpha(t,v)| <= C A_r r^(-2) min(1,w^2),     (LSG3.4)

by the uniform second derivative of g_r, contraction under convolution,
and the bounded range for |w|>=1. A sharper split is possible but is
not needed below.

## LSG4. The exact soft row is polynomially close to scalar

Let H(u)=max(-1,min(1,u)), m0(w)=min(1,w^2), and choose

    L=L_alpha=r^(-8).

CER's soft row for I=0 is

    q_r(t,v,w)
       =m-a H(D_w U_alpha(t,v)/(alpha L m0(w))).       (LSG4.1)

By (LSG3.4), the argument of H is bounded by C A_r r^5. It is therefore
strictly inside [-1,1] for small r, on every state, mark and time. Thus

    q_r=m-(a/(alpha L))D_w U_alpha/m0,
    ||q_r-m||_infinity <=C A_r r^5 =:theta_r.          (LSG4.2)

For small r these rates lie in the ORIGINAL interval [lambda,Lambda].
They are continuous in (t,v) for every nonzero mark, periodic in v,
and increment-even.

Existing actual laws can be constructed by replacing sufficiently small
marks with m, making the remaining finite-rate state-dependent change
from an additive law, and then passing to a tight path limit. Compact
smooth test generators are continuous in (t,v), while the omitted
small-mark second moment vanishes uniformly. This is precisely the
actual-law compactness interface already written in RSG3/CER3.
No arbitrary-Borel existence theorem is needed.

Every such law satisfies LFC with scalar reference m, epsilon=0 and
vartheta=c_sigma theta_r. Its initial law is the same uniform period.
Therefore, uniformly in physical time and every real velocity frequency,

    |E_q exp(i eta V_t)-E_m exp(i eta V_t)|
                                      <=theta_r/m.    (LSG4.3)

The additive m reference has Haar periodic velocity marginals. Hence
for every absolutely summable periodic Fourier test F,

    |E_q F(V_t)-int F dHaar|
                          <=(theta_r/m) sum_n |Fhat(n)|. (LSG4.4)

This quantitative comparison is what permits the EXPLICIT polynomial
choice L=r^(-8), rather than an unspecified very large L.

## LSG5. Actual generator and source variation

For each j and s in I_j use the periodic test

    F_(j,s)(v)=exp(-i n_j v)L0 P_s^b g_r(v).

Its Wiener norm is at most C A_r r^(-sigma), by (LSG3.3). Applying
(LSG4.4) at physical time t=T-s and then using the Fourier coefficient
lower bound in LSG3 gives

    E_q |L0 P_s^b g_r(V_(T-s))|
       >= c_sigma n_j^sigma e^(-2)c0 A_r r
                           -C theta_r A_r r^(-sigma).

Summing the disjoint time intervals, whose total length is at most T,
yields the ACTUAL-law bound

    E_q integral_0^T |L0 U_alpha(t,V_t)|dt
       >= c A_r r N_r-C theta_r A_r r^(-sigma)
       >= c r log(1/r)-C r^(5-sigma).                 (LSG5.1)

Since sigma<2, the last error is o(r). There is no passage of an
absolute-value test through weak convergence without a quantitative
test norm; the displayed complex Fourier tests pay it directly.

The exact field source under q_r is

    G_r(t,v)=(m-b)L0 U_alpha(t,v)
        -(a/(2alpha L)) integral
                         [D_w U_alpha(t,v)]^2/m0(w)nu(dw).    (LSG5.2)

The integral is nonnegative, bounded, and continuous. The coarse estimate
(LSG3.4) gives

    integral [D_w U_alpha]^2/m0 nu <=C A_r^2 r^(-4).

Since 1/(alpha L)=r^7, its total contribution on the fixed horizon is
at most C r^3. Taking absolute values in (LSG5.2), using m-b>0 and
(LSG5.1), proves

    E_q integral_0^T |G_r(t,V_t)|dt
         >=c r log(1/r)-C r^3
         >=c' alpha log L_alpha.                       (LSG5.3)

Clipping changes nothing: U_alpha already lies in [0,1]. Thus this is
also the exact clipped-source variation. The factor log L=8log(1/r)
has been paid with an explicit polynomial relation, not inferred from
an uncontrolled Hessian-dependent threshold.

Moreover integral|D_w U|nu>=2|L0 U| pointwise. Equation (LSG5.1) therefore
gives the same logarithmic lower bound for the full expected absolute
velocity curvature under the soft law.

## LSG6. The actual soft-law jump energy remains O(alpha)

For U=U_alpha(t,.) define Gamma_1 U=int[U(v+w)-U(v)]^2nu(dw).
The identity

    Gamma_1 U=L0(U^2)-2U L0 U

and the Wiener algebra inequality
|k+l|^sigma<=C_sigma(|k|^sigma+|l|^sigma) show from (LSG3.3) that

    sum_n |(Gamma_1 U)hat(n)|<=C A_r^2 r^(-sigma).      (LSG6.1)

Under Haar measure, the original heat equation gives

    integral_0^T int Gamma_1 U dHaar dt
        =b^(-1)[||g_r||_2^2-||P_T^b g_r||_2^2]
        <=C A_r^2 r.                                  (LSG6.2)

Since q_r<=Lambda and Gamma_1 U>=0, (LSG4.4)--(LSG6.2) imply

    E_q integral_0^T Gamma_(q_r) U(t,V_t)dt
       <=Lambda {C A_r^2 r+
                    C theta_r A_r^2 r^(-sigma)T}
       <=C r=C alpha.                                 (LSG6.3)

Thus the logarithmic source growth is not an artifact of losing the
generic O(alpha) quadratic jump-energy budget. It coexists with that
budget on the ACTUAL near-scalar law.

Applying (LSG4.4) to U itself also gives
sup_t E_q U(t,V_t)<=C alpha, because its Wiener norm is O(A_r) and
theta_r=O(r^5). This is a deterministic-time one-branch mean estimate.
No corresponding uniform optional-stopping bound is claimed.

## LSG7. Hard sign, exact limitations, and next obligation

For the same U_alpha, TSC applied to its original true b-stable
martingale yields a hard-sign actual law with nonnegative deficit,
initial mean mu_r=O(alpha), and decreasing curvature compensator.
Consequently its absolute-curvature budget is O(alpha), uniformly
in r. The soft-law source and curvature in (LSG5.3) belong to a
DIFFERENT actual law, and cannot inherit that hard-law budget.

Compared with RSG, this construction replaces many bounded-amplitude
oscillations by one positive concentrated bump. Its logarithmic number
of resolved heat scales forces alpha log L rather than only
alpha sqrt(log L). It rules out a general o(log L) estimate for source
TOTAL VARIATION from the listed partial inputs.

The research route can still use either:
(a) a genuinely ancient/two-spatial-anchor property ruling out this
terminal layer; or
(b) a signed or stopping-time source control adequate for the spatial
classifier, without bounding total variation by o(alpha log L).

The single tag, absence of a unit initial gap, and finite terminal horizon
are explicit. Nothing in LSG supplies an admissible counterexample to
the original Hölder estimate.

Dependencies used: LFC (current_lower_order_fourier_comparison.md,
blob 3636fc9cb6fa1fcdc1b0598c334e32c7531ee0f7) for (LSG4.3);
CER/RSG for the stated finite-annulus actual-law construction; TSC and
MRP for the hard-sign statement. The Fourier lower bound, polynomial
threshold choice, source formula and energy check are derived above.
