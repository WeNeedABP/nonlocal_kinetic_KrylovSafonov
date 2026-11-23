# Moreau price contact and the actual two-source Gaussian triple

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **MTC37**.
Status: proved weighted negative-power contact, exact actual triple
marginals and native action transfer. A raw-shadow feasibility debit
remains; no complete selected-row comparison is claimed.

## 1. Exact objective and source inputs

Use QSE37, exact `ffc8eb9089f566b50757e9585d72eb0c371b3139`, and its
OWN actual law QSL37, `6a6785bc7c7751d3f270abc2f932e53d56fc5a68`.
Their independent root audit is
`b94b7ab12602bb7eb92b33a6bbb5edaee28f4014`. Read QPW37,
`potential_quadratic_envelope_normalization_and_parameter_window.md`,
exact `c337495c490be8db08d030dac395896bb9bb237f`, in full. Its
maximum principle and total-price proof are used below; none of its
conditional enhanced-reserve premise is assumed.

The actual native action ledger is PTO37 version 2,
`9d9658fc62b7ef59c2feadd6a1236d3d38b14f60`, independently audited at
`9592cbb995974f089380f3d2b8ca25f240a9e77d` and
`de7cc332e05bdbdac8e7b266088a6aa610947289`. Its unweighted pooled
native ledger depends only on VSL's source constraints, and therefore
holds on QSL. The old power law's NPP/CTP contact estimates are NOT
transferred to the new optimized source s.

Fix k>=1, c=(k+1)/k, `0<p<=1/4`, `m=2/p` and
`eps=1/(m-1)=p/(2-p)`. On a nonzero slot put

    r=v-s, A=K(s^m mu), P=K mu, R=A/P,
    B=K(R^(p-1)), C=s^mB=k s r,
    pi_eff=2c k r, chi=C/s^2=k r/s,
    w=B^(-eps)=s chi^(-eps).                           (M1)

The last expressions are used where s>0. Where v=0, also s=r=0
and the price measure vanishes. A zero entire slot is omitted.
QPW proves canonically `0<=s<=1/c` and

    int pi_eff dmu<=2M,
    int r dmu<=M/(k+1), int C dmu=N_p(s)<=M.           (M2)

All constants below are uniform in p,k and the original finite prior,
except the explicitly displayed logarithm of k or native action factor.

## 2. A weighted contact estimate without native polynomial lower mass

For 0<eps<=1/7 and 0<x<=1,
`0<=x^(1-eps)-x<=C eps`. For x>=1,
`0<=x-x^(1-eps)<=eps x log x`. Therefore M1 gives

    int pi_eff |w-s|dmu
      =2c int s^2 |chi^(1-eps)-chi|dmu
      <=C eps M+C eps int_(chi>=1) C log chi dmu.      (M3)

Since 0<=r<=1 and chi=k r/s,

    log chi<=log k+log(1/s),
    int C log(1/s)dmu
       =k int r s log(1/s)dmu<= (k/e)int r dmu<=M/e.   (M4)

Thus the exact old conditional/old optimum contact obeys

    int pi_eff |w-s|dmu<=C M p log(e k).               (M5)

No fixed native stage, Gaussian support ball, polynomial mass lower
bound, floor or source-prior replacement is used in M3--M5.

There is a useful weighted version. For every fixed 0<=a<1,

    int pi_eff |w-s|s^(-a)dmu
                              <=C_a M p log(e k).     (M6)

Indeed the small-chi term is bounded by C eps s^(2-a), and on the
large-chi term use
`C s^(-a)=k r s^(1-a)` together with the bounded function
`s^(1-a)log(1/s)` and M2. If the original native field is
v=u^alpha, then s<=u^alpha gives, for every fixed 0<=b<alpha,

    int pi_eff |w-s|u^(-b)dmu
                              <=C_(b/alpha) M p log(e k). (M7)

Zero native features carry zero price, so these formulas use their
natural zero-price interpretation there. M6 is not claimed for a>=1.
The estimates do not say that w-s has a sign, or that its full physical
generator is small merely because its weighted mean is small.

## 3. The exact original-source/output/base-source triple

Let

    rho_z(dy)=K(y-z)R(y)^(p-1)dy/B(z),
    pi_base,y(dx)=K(y-x)mu(dx)/P(y).

Define the ORIGINAL analytic triple

    dXi(z,y,x)=pi_eff(z)mu(dz)rho_z(dy)pi_base,y(dx).   (M8)

Its z marginal is exactly pi_eff mu. Conditional Holder in the
actual base Gaussian posterior gives

    K(s^(m-1)mu)<=P R^((m-1)/m).

Hence its y marginal obeys

    Xi(dy)=2c R(y)^(p-1)K(s^(m-1)mu)(y)dy
             <=2c P(y)R(y)^(p/2)dy<=2P(y)dy,         (M9)

using `R^(1/m)<=ess sup s<=1/c`. Resampling only the exact base
posterior in M8 therefore gives

    Xi(dx)<=2mu(dx),
    Xi(dz)<=2(k+1)v(z)mu(dz).                         (M10)

These are true marginal inequalities, not a declaration that the
triple is a physical pair history. Both source slots remain tied to
the same original prior. For two native colors the output/base bound
is at most 4 times the original mass; the sending bound can use the
disjointness of their v_i.

Let q(x,w) be the actual even physical row at the base source and
put

    qhat(z,w)=E_(rho_z) E_(pi_base,Y) q(X,w).           (M11)

This is even and stays in the original row box. It is a literal
Euler-conditional transported row, not the own-output row
`qbar_base(z,w)=K(q mu)(z)/P(z)` evaluated at the sending phase.
The two expressions generally differ.

## 4. Both native action ends are now paid

For every nonnegative source test T,

    int T(x)dXi<=2int T dmu,
    int T(z)dXi<=2(k+1)int v T dmu.                  (M12)

Apply this to the actual native tests
`T_j=|Yv_j|+J_(v_j)+B_j^chain`, j=0,1, with all physical marks.
PTO's pooled source ledger on this new law yields the history bound

    int dt int [T_0(z)+T_1(z)+T_0(x)+T_1(x)]dXi
                         <=C(k+1)[e_0+M int F(t)dt]. (M13)

Here `F=alpha C_cap/H+eta` and e_0 is the true native entrance
feature defect. If the two cohorts enter at distinct times, apply
and add their genuine ledgers as in PTO; no fictitious common entrance
is inserted. M13 evaluates no unweighted action under a different
physical law. Its k dependence is explicit.

In particular, because qhat remains in the box, the sending-source
feasibility expression evaluated with qhat has pi_eff-weighted absolute
native part at most the right side of M13, plus the scalar F term
paid by M2. The same is true at the actual base source x. Thus the
old amplified native sending-action problem is absent for this new
material price. This conclusion alone does NOT repair qhat into a
source-feasible optimizer or pay a raw dual multiplier.

## 5. Exact constraint debit and the surviving multiplier

For clarity fix one original active source and finite annulus. Use
SPS's convention `d=delta^2(1-v)`, full raw coefficient A, capacity c_z,
and the actual QSL raw optimum

    V(c_z)=max_(0<=r<=Q, int r d<=c_z) int r A.

Let its multiplier be lambda>=0 and its native material price be
pi_eff>=0. For any row rhat in the same box, even if infeasible,
ordinary duality gives

    pi_eff c_z+V(c_z)
       >=int rhat(A+pi_eff d)
                  +(pi_eff+lambda)(c_z-int rhat d).   (M14)

The pi_eff part of the negative constraint defect is controlled by
M13 and the original native ledger. The lambda part is different.
Bounded pi_eff does not imply lambda<=C(k), and M10 does not turn
a lambda(z) weight into a bounded source measure. The exact KHG
headroom gain can pay an allocated lambda J term, but a comparison
must establish the needed coefficient and cannot spend that gain
twice. M14 records the remaining obligation explicitly.

There is also an important Fubini distinction. Directly evaluating
qbar_base at a sending source z creates the joint

    mu(dz)mu(dx)K(z-x)/P(z),                          (M15)

whose x marginal is
`mu(dx) int K(z-x)mu(dz)/P(z)`. It is NOT the marginal in M10 and
has no bound of 2mu from M9. Any use of the dominated triple must
retain the genuine Gaussian output y as in M8 before applying an
actual row optimum at x. The own-output BPR comparison and M8
cannot be silently interchanged.

## 6. What the contact estimate does not remove

M5 approximates the auxiliary negative-power field w by the optimized
source s under its exact price. It does not approximate v by s under
that same weight. The term `int pi_eff(v-s)=2c k int r^2` need not
vanish when k grows. It belongs to the actual quadratic penalty.
Formally, whenever the derivatives are justified on common annuli,

    pi_s A_q r=k A_q(r^2)-k Gamma_q(r).                 (M16)

This is the exact reason the quadratic receiving square and envelope
penalty must be retained in a source-contact argument. Treating r as
an arbitrary small material error would lose M16. Neither M5 nor
M16 proves a small full-generator contact error or a complete current
comparison; they are precise inputs for that remaining step.

