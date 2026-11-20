# Original height birth controls the complete bridge variation and its Gaussian matrix tests

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **BVT34**.
Status: exact bounded-height martingale estimate and same-carrier signed
matrix transfer. Its all-mark/age error vanishes on the native slow-power
diagonal. It does not sign the remaining passive matrix action.

Inputs: the actual KW/germ bridge, exact
**9bfb5918afe47d56e99dd4c26581d91708f5ecf4**; VSB34 v2, exact
**462a7f83638590d849d77dd1b12a590759237a51**; PSC34, exact
**e9cf27c1c841f42c11944548da1f5a3c3dc57c2d**; and FFD34, exact
**73931ea9295ced3453f43d54e14657756b0ed325**. The latter was fully
reconstructed in audit **98251ed18fbdd96c4eed0ff2cd562c76240fd998**.

## 1. A one-mark maximal estimate includes the initial germ

Fix the actual incoming parent and original mark Q. Let `u>=1` be
the physical pre-height, let the true capped receiving height be
`V>=1`, and let

    U_s=E[V|F_s],      F(x)=x^(-p),      p>0,
    D=E[D_F(V,u)],
    D_F(v,u)=F(v)-F(u)-F'(u)(v-u).                  (BVT1)

The filtration is the actual attached bridge filtration. Its initial
germ need not be trivial. Conditional expectations in this section
are conditional on the incoming parent and Q, not on an observation.
Bounded capped V makes every martingale below integrable. The same
argument applies to an integrable V by bounded localization when the
displayed D is finite.

The elementary scalar inequality

    (sqrt(F(v))-sqrt(F(u)))^2<=D_F(v,u)             (BVT2)

holds for all positive u,v. Indeed, with
`z=sqrt(F(v)/F(u))`, the difference of the right and left sides,
divided by F(u), is

    2(z-1)+p(z^(-2/p)-1)>=0,

by the tangent inequality for the convex function `z^(-2/p)` at one.
Since F(u),F(v)<=1 on the present domain,

    |F(v)-F(u)|^2<=4D_F(v,u).                      (BVT3)

Let `H_s=E[F(V)|F_s]` and `K_s=H_s-F(U_s)`. Conditional Jensen shows
`0<=K_s<=1`; K is a nonnegative supermartingale. If `m=E V`, then

    E K_0<=E F(V)-F(m)<=D.

This includes all initial hidden information: `E F(U_0)>=F(m)`.
Doob's L2 inequality and the nonnegative supermartingale maximal
inequality give

    E sup_s |H_s-F(u)|^2<=4E|F(V)-F(u)|^2<=16D,
    E sup_s K_s^2<=2 E K_0<=2D.

For the second assertion integrate
`P(sup K>lambda)<=E K_0/lambda` over `0<lambda<1` with weight
`2lambda`. Therefore

    E sup_(0<=s<=1)|F(U_s)-F(u)|^2<=36D.            (BVT4)

No Brownian representation, Markov assertion, gradient of a native
height, or trivial-germ premise is used. In particular BVT4 controls
the entire bridge by the original once-paid Bregman jump, including
its finite arithmetic entrance and all later disclosure curvature.

## 2. A differential Hellinger functional is Lipschitz after a common feature floor

Let mu be a finite common latent carrier of mass `M<=M_*`. It includes
the actual parent, bridge path/current state and every retained row
tag. Observe it with one positive Gaussian K of actual covariance
Sigma and current embedding D. Put

    Xi=D^T Sigma^(-1)(y-Z),
    Kappa=D^T Sigma^(-1)D,     kappa_G=tr Kappa.

For two pairs of latent features `f_i,h_i` assume

    k<=f_i,h_i<=1,     0<k<1,     i=0,1.

Let `n_i^f=K[f_i mu]`, `n_i^h=K[h_i mu]`, with their complete optimal
Hellinger tests `T_i^f,T_i^h`. Let A be any common latent symmetric
matrix tag with `||A||_op<=A_*`, independent of output y. No derivative
of A is assumed. Define the signed diffusion functional

    L_A(f)=sum_i int T_i^f(y)
                    D_j D_l K[A_jl f_i mu](y)dy.  (BVT5)

Then a dimension-independent numerical C (or a structural dimensional
constant if another matrix norm is used) satisfies

    |L_A(f)-L_A(h)|
       <=C k^(-3/2) A_* kappa_G
                      sqrt(M int sum_i|f_i-h_i|^2 dmu). (BVT6)

Here is a direct proof that preserves all posteriors. Write `r=K mu`
and `x_i=n_i/r`; every x_i is in [k,1]. The map
`T_i(x)=sqrt(x_(1-i)/x_i)/2` has first derivatives bounded by
`C k^(-3/2)` on that square. Thus

    |T_i^f-T_i^h|
       <=C k^(-3/2) E_raw[sum_j|f_j-h_j||y].       (BVT7)

Also `|T_i^h|<=1/(2sqrt k)`. The exact Gaussian Hessian is

    D_jD_l K=(Xi_j Xi_l-Kappa_jl)K,

so its contraction with A has magnitude at most
`A_*(|Xi|^2+kappa_G)K`. Split the difference in BVT5 into a flux
difference at fixed tests and a test difference at fixed flux.
The first is bounded by
`C k^(-1/2) A_* kappa_G sqrt(M int sum|f-h|^2 dmu)`.
For the second, apply Cauchy--Schwarz under `r(y)dy` to BVT7 and
the raw conditional expectation of `|Xi|^2+kappa_G`. Jensen and the
Gaussian fourth moment give

    int r(E_raw[|Xi|^2+kappa_G|y])^2dy
       <=M E_Gauss(|Xi|^2+kappa_G)^2
       <=6M kappa_G^2.

This proves BVT6. It requires neither a pointwise bound for an output
score nor a derivative of a conditional row coefficient.

The same result applies with A=I to the pure heat/antiheat functional.
Thus it transfers the COMPLETE original signed diffusion action,
not merely its unweighted population mass or an unsigned covariance
upper bound. A physical factor Q/2 and mirror factor -bQ multiply
the right side by at most `C Q(A_*+2b)`.

## 3. Original Palm integration produces an integrable square-log weight

Use the exact PSC/SFC strictly future clock experiment. Its future
Gramian has Schur quantity c0>0 and is independent of the actual
incoming physical law at a deterministic time. The actual mirror
covariance is `2b[Gamma_r+Q(1-s)DD^T]`. Thus

    kappa_G(s)=d/[2b(Q(1-s)+c0)],
    int_0^1 Q kappa_G(s)ds
                        =d/(2b) log(1+Q/c0).      (BVT8)

An extra positive Gaussian floor only decreases this trace. All
formulas below can first be proved at that floor and on finite mark
bands, and then passed through the nonnegative bounds.

Let `B(t)` denote the sum, over both native height fields and the
actual incoming carrier, of the original residual-branch expected
Bregman jumps integrated against `nu_a(dQ)=c_a Q^(-1-a)dQ`.
The original residual branch rate is retained on both sides, or
absorbed into the displayed structural constants. Since every
original Bregman jump is nonnegative, its time integral is bounded
by the full once-paid VSB source.

Compare the actual arithmetic features and frozen pre-features,
using the honest common floor

    f_i(s)=(1-2k)F(U_i(s))+k,
    h_i=(1-2k)F(u_i,pre)+k,     0<k<1/2.           (BVT9)

Apply BVT4 before integrating the fraction. BVT6--8 and Cauchy--Schwarz
in the ORIGINAL Q measure then use the finite exact scalar integral

    int nu_a(dQ) log^2(1+Q/c0)=C_a c0^(-a).        (BVT10)

At zero the integrand has order `Q^(1-a)`; at infinity its logarithmic
square is integrable against `Q^(-1-a)`. This is why integrating the
fraction AFTER replacing the variation by its supremum is useful.
Squaring the pointwise leverage first would incorrectly demand the
infinite first moment of the stable clock.

The result at each (t,r), averaged over the permitted future clock, is

    |all-Q signed matrix/mirror transfer error|
       <=C k^(-3/2)b^(-1)(A_*+2b) r^(-1/2)
                                                    sqrt(B(t)). (BVT11)

The stable negative-moment estimate used here is
`E c0^(-a/2)<=C r^(-1/2)`. No factorization of a source-dependent
future clock weight is used: B(t) is independent of the strictly
future copy in this particular experiment. This independence would
have to be checked again in a different full-clock conditioning.

For any nonnegative physical weight psi and age weight w,

    total transfer error
       <=C k^(-3/2)b^(-1)(A_*+2b)
          [int_epsilon^R w(r)r^(-1/2)dr]
          sqrt[(int_0^T psi dt)(int_0^T psi B(t)dt)]. (BVT12)

For `w(r)=(R/r)^delta` with `0<=delta<1/2`, the age bracket is at
most `R^(1/2)/(1/2-delta)`, uniformly as epsilon decreases to zero.
Thus the original O(p) scalar birth gives an O(sqrt p) signed
matrix transfer, with only the displayed floor and structural costs.

## 4. Bounded intrinsic modifications preserve the same transfer

One may multiply BOTH pairs in BVT9 by the SAME actual latent weight
`z_s`, with `0<z_s<=H_*` and independent of output y. For example
`z_s=exp(epsilon_pot w_Q P_s)` is the exact bounded EBI or ICT
modification. Regard `z_s mu` as the common raw carrier in BVT6.
Then its mass and squared feature error are each at most H_* times
the old ones, so BVT11--12 only gain the factor H_*.

The signed matrix tag must still be the SAME actual tag under the
two compared populations. The current, intrinsic drift, finite
entrance and endpoint faces of a modified feature have their own
exact equations; BVT6 does not compare those terms by omission.
An unbounded intrinsic energy tag is not covered by this bounded-tag
statement.

## 5. A second, separate transfer reaches the actual passive labels

At a physical time the native common-carrier comparison FFD9 gives

    int sum_i|F(u_i,pre)-1_(I=i)|^2 dmu_t
       <=C_T[p+alpha^p+alpha]+o_j(1)=:e_alpha+o_j(1). (BVT13)

The square is bounded by the corresponding absolute difference.
Keep the actual bridge phase and matrix, but replace the frozen
features in BVT9 by

    ell_i(I)=(1-2k)1_(I=i)+k.

The feature difference is now independent of current Q. Instead of
BVT10 use

    int nu_a(dQ) log(1+Q/c0)=C_a' c0^(-a),
    E c0^(-a)<=C/r.

BVT6 therefore gives the additional total error

    C k^(-3/2)b^(-1)(A_*+2b) sqrt(e_alpha)
                          int_epsilon^R w(r)dr/r. (BVT14)

It is distinct from the original-birth term BVT12 and retains its
genuine fine-age factor. With the FFD diagonal, `m=log L` and
`delta=c_w log m/m`, that factor is at most
`C m^(1+c_w B+o(1))/log m`. Choose a temporary label floor
`k=L^(-zeta)` where

    0<3zeta<min(1,c_p).

Then BVT12 and BVT14 both tend to zero, since
`p=c_p log L/L`, `alpha^p=L^(-c_p)`. The floor's own fine-face error
also vanishes after multiplication by the FFD weight, which is only
a fixed power of m. All native classical exits are taken to zero
FIRST at each fixed set of parameters and this fixed positive floor.

## 6. Exact gain and exact limitation

The complete signed Gaussian matrix and mirror action for the
actual arithmetic-height features can now be transferred, in this
strictly future-clock experiment, to the corresponding passive-label
action on the SAME actual intermediate phase, row and Gaussian
observer. The error tends to zero on a legal native diagonal and is
paid by the original source plus the separate physical feature
comparison. All entropy tests move honestly in BVT6.

This does not replace the intermediate phase by the incoming or
receiving phase, freeze a Q-dependent Gaussian observation, transfer
an unbounded coefficient energy, or show that the passive signed
matrix action is nonnegative. In particular it does not remove the
SIM incoming Gaussian-score term or the arbitrary incoming scalar
row covariance. Those are still precise mathematical obligations.

The useful new interface is that a proposed bounded-tag signed
matrix estimate on passive cohorts and one on the actual arithmetic
heights are equivalent up to the controlled vanishing errors above.
One need not pay their difference by a new risk-log history or assume
an independently sampled posterior/source.
