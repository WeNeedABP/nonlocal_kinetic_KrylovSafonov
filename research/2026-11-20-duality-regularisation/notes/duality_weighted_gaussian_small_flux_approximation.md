# A weighted Gaussian approximation of the complete small-variance matrix flux

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **WGA34**.
Status: exact positive hard-variance split, weighted density-power
matrix approximation and explicit coefficient-scale equation. The
critical tail/scale debits and kinetic transport are retained.
No generic adjoint phase Lq conclusion is claimed.

Complete inputs read: PMG34, **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**;
RFD34, **23960b06970d64b9cfc76a75f115405c27a212d2**; SFG34,
**e2ee7ca3bf540b79bc180e7ff3d541058da119d3**, audited here at
**2c82a3828f555fc6b1e0fb500a54f68250fdc09c**; and the root's fixed
observer finite-tail estimate UFT34,
**ae8a1a35e03fa520a57fafbe6f2c256c2a857ae5**. SFG's soft cutoff is
useful for pointwise receiver estimates. Here a HARD variance cutoff
has a different advantage: uniform exponential moments of the entire
small-flux displacement make a weighted Gaussian approximation valid
even though a pointwise flux-to-Gaussian ratio need not be bounded.

## 1. Positive original-variance split and its actual matrix measure

Write sigma=2a, 0<a<1, and b=1-a. At each physical source z freeze
its actual even row `lambda<=k_z(w)<=Lambda`. The stable Gaussian
mixture uses the same c_(d,a) as PMG/RFD. Split its ORIGINAL physical
variance theta at R^2. The tail theta>R^2 is a genuine positive
finite channel of rate at most `C R^(-sigma)`; it remains in the law.

Let N_(z,R) be the positive PMG matrix measure formed by integrating
the genuine bracket over `0<theta<=R^2`. The exact operator identity is

    L_(small),z phi(v_0)
       =(1/2)int N_(z,R)(dw):D_v^2 phi(v_0+w).     (WGA1)

Define

    Z_R=c_(d,a) R^(2-sigma)/(1-a),
    Q_(z,R)(dw)=N_(z,R)(dw)/Z_R,
    A_R(z)=int Q_(z,R)(dw).                       (WGA2)

Q is a positive symmetric MATRIX measure, not a probability in each
entry. It is even in w. There are structural constants c,C>0 such that

    lambda I<=A_R(z)<=Lambda I,
    int exp(c|w|^2/R^2) tr Q_(z,R)(dw)<=C,
    int w_j Q_(z,R)(dw)=0.                        (WGA3)

The first assertion has an exact source-side calculation. Apply the
PMG martingale identity to the quadratic `w w^T`, initially with a
cutoff and then using its finite Gaussian second moment. It gives

    A_R(z)=b R^(-2b) int_0^(R^2) theta^(-a)G_z(theta)dtheta,
    G_z(theta)=theta^(-1)
                  int w w^T k_z(w)gamma_theta(w)dw,
    lambda I<=G_z(theta)<=Lambda I.               (WGA4)

For the exponential moment, the PMG current displacement at elapsed
variance ell is the conditional mean of the true Gaussian-tilted
endpoint. Convex Jensen bounds its exponential square moment by the
endpoint's; the latter is bounded uniformly for theta<=R^2 because
k_z is bounded above and below. The actual bracket J_q^2 is uniformly
bounded, so the same estimate holds under the integrated matrix flux.
Evenness gives the last line of WGA3. No source-row derivative is used.

The scalar constant-row observation is also explicit: before division
by its mass, its kernel is

    J_R(w)=(1/a)int_0^(R^2)
                 [ell^(-a)-R^(-2a)]gamma_ell(w)dell.

Its mass is R^(2-sigma)/(1-a), and its normalized version is a
probability mixture of Gaussians with variances at most R^2.

## 2. A centred matrix-measure Gaussian Taylor lemma

Let K_Sigma be a positive Gaussian of ACTUAL covariance Sigma in
R^m. Let D embed the velocity displacement into the observed phase.
Set

    delta=R^2 ||D^T Sigma^(-1)D||_op.

For a sufficiently small structural delta_0, assume delta<=delta_0.
For each source z define the normalized kernel error

    E_z(y)=int K_Sigma(y-Dw)Q_(z,R)(dw)
                                             -A_R(z)K_Sigma(y). (WGA5)

For any fixed derivative embedding B and j=0,1,2,

    |D_B^j E_z(y)|^2/K_Sigma(y)
       <=C_j delta^2 kappa_B^j K_(2Sigma)(y),
    kappa_B=tr(B^T Sigma^(-1)B).                   (WGA6)

The constants are uniform in the source and in Sigma, R after the
displayed rescaling. For j=0 take kappa_B^0=1.

To verify the key bound, whiten the Gaussian: Y=Sigma^(-1/2)y and
U=Sigma^(-1/2)Dw. The kernel ratio is
`exp(Y.U-|U|^2/2)`. Its linear term Y.U integrates to zero by WGA3.
Taylor's remainder is bounded by a polynomial in |Y|,|U| times
`|U|^2 exp(|Y||U|)`. Use
`|Y||U|<=|Y|^2/16+4|U|^2` and WGA3. For small delta the integrated
remainder is at most
`C delta(1+|Y|)^C exp(|Y|^2/16)`.
Squaring and multiplying by the original Gaussian absorbs the
polynomial into K_(2Sigma). Differentiating the original Gaussian
first gives the same proof for j=1,2, with the factors kappa_B^j.
Matrix entries are bounded by the positive trace measure throughout.

This is a weighted kernel statement. It does NOT assert
`|E_z(y)|<=C delta K_Sigma(y)`, which is generally false in far tails.

## 3. The complete flux approximation has its own moving density weight

Let mu be any finite positive original source measure, with the actual
row attached to each source and no phase-density or moment assumption.
Its observed density and frozen covariance-label numerator are

    n=K_Sigma*mu,
    M_R=K_Sigma[A_R mu].

The complete normalized observed small flux is

    F_R(y)=int mu(dz)int K_Sigma(y-z-Dw)Q_(z,R)(dw),
    E_R=F_R-M_R.                                  (WGA7)

For EVERY 1<=q<=2, WGA6 gives

    int n^(q-2)|D_B^j E_R|^2
             <=C_j delta^2 kappa_B^j int n^q,
    j=0,1,2.                                      (WGA8)

First Cauchy--Schwarz against the ACTUAL source posterior gives

    |D_B^j E_R(y)|^2/n(y)
       <=int |D_B^j E_z(y-z)|^2/K_Sigma(y-z) mu(dz).

Insert WGA6, multiply by n^(q-1), and integrate. The remaining
pairing is at most int n^q because

    K_(2Sigma)*mu=K_Sigma*n,
    int n^(q-1)(K_Sigma*n)<=||n||_q^(q-1)||K_Sigma*n||_q
                                                  <=int n^q. (WGA9)

For q=1 it is simply conservation of mass. This proof retains the
actual row and input/output posterior; it uses a common convolution
Lp contraction only in the final, already matched scalar pairing.

WGA8 also proves the same weighted approximation for the scalar
potential `Psi_R*n-n`. The matrix version is stronger: it identifies
the entire observed flux with the uniformly elliptic frozen-parent
label A_R, up to the controlled error, rather than merely comparing
two uncoloured scalar masses.

## 4. Exact density-power price of the flux error

For 1<q<=2 the Gaussian-mixture density has the test estimate

    int n^(2-q)|D_B^2(n^(q-1))|^2
                 <=C(q-1)^2 kappa_B^2 int n^q.     (WGA10)

Indeed the Gaussian posterior formulas express D_B n/n and
D_B^2 n/n as conditional first and second Hermite moments. Jensen
bounds the required squares by a fourth Gaussian moment. Multiplying
that moment by K_Sigma is bounded by `C kappa_B^2 K_(2Sigma)`.
Equation WGA9 then proves WGA10, including the term with
`(q-2)(D_B n/n) tensor (D_B n/n)`.

For the physical velocity direction B=D, pair the actual normalized
flux error with the complete density-power Hessian. WGA8 and WGA10
give

    |(Z_R/2)int E_R:D_D^2(n^(q-1))|
        <=C(q-1)Z_R delta kappa_D int n^q.          (WGA11)

This is the contribution to the derivative of `int n^q/q`. The test
itself is the current density power; no source-frozen test is used.
Gaussian positivity, the displayed integrable bounds and compact
cutoffs justify the integrations by parts without a velocity moment
of mu. The zero-mass case is trivial.

## 5. The source-side covariance label has an exact scale equation

The boundary differentiation of WGA4 yields

    R partial_R A_R(z)=2(1-a)[G_z(R^2)-A_R(z)].    (WGA12)

This is a bounded equation in the original source row, with
`||R partial_R A_R||<=C`. The heat-averaged G_z is smooth in R>0
even if k_z is only measurable in displacement. Arbitrary dependence
on the sending phase is not differentiated.

In particular, for `R(h)=varkappa h^(1/sigma)`,

    |partial_h A_(R(h))(z)|<=C/h.                  (WGA13)

At fixed physical time, let the Gaussian observer covariance Sigma_h
have positive derivative and put

    L_h=(1/2)dot Sigma_h:D^2,
    n_h=K_(Sigma_h)*mu,
    M_h=K_(Sigma_h)[A_(R(h))mu],
    B_h=M_h/n_h,
    S_h=K_(Sigma_h)[(partial_h A_(R(h)))mu].

Then the exact auxiliary equations are

    partial_h n_h=L_h n_h,
    partial_h M_h=L_h M_h+S_h,       |S_h|<=C n_h/h. (WGA14)

Thus the changing coefficient label is not silently treated as
passive. Its complete scale source is visible and bounded on the
same observed mass. For example, writing `D_h=dot Sigma_h/2`, a direct
product computation gives

    (partial_h-L_h)(n_h^q |B_h|^2)
       =-q(q-1)n_h^q |B_h|^2 |grad log n_h|_(D_h)^2
        -2n_h^q |grad B_h|_(D_h)^2
        -4(q-1)n_h^q sum_jk B_h,jk
                  grad B_h,jk . D_h grad log n_h
        +2n_h^(q-1) B_h:S_h.                      (WGA15)

For `1<q<=5/4`, Young's inequality absorbs the mixed gradient with
one unit of the second term, leaving a nonpositive additional
log-density gradient term. Hence, after integration,

    partial_h int n_h^q|B_h|^2
       <=-int n_h^q |grad B_h|_(D_h)^2
                                      +(C/h)int n_h^q. (WGA16)

Its integrated form retains BOTH auxiliary endpoint potentials.
Multiplying this estimate by an amplitude epsilon multiplies its
coercivity and its C/h source by that same epsilon.

## 6. Natural kinetic scaling and the exact unclosed ledger

Put `p_kin=2/sigma>1` and take a standard positive kinetic Gaussian
covariance of the form

    Sigma_h=c_* varkappa^(2-sigma) h^(p_kin)
                 [[a0 h^2,b0 h],[b0 h,c0]] tensor I_d. (WGA17)

Choose fixed shape parameters with b0<0, Sigma_h>0 and dot Sigma_h>0.
They may also be chosen so the usual local physical transport matrix
combined with the uniformly elliptic mean covariance label is
positive; all such structural choices stay explicit. For the fixed
vertical physical velocity direction,

    kappa_D comparable to varkappa^(sigma-2)h^(-2/sigma),
    delta comparable to varkappa^sigma,
    Z_R kappa_D comparable to h^(-1).              (WGA18)

Choosing the structural varkappa small therefore makes WGA11

    C(q-1)varkappa^sigma h^(-1) int n_h^q.         (WGA19)

The original tail, however, has the separate UFT34 cost

    C(q-1)varkappa^(-sigma)h^(-1) int n_h^q.       (WGA20)

It is not part of the small Gaussian approximation. The covariance
scale source in WGA16 is also still `C/h int n_h^q`, with the
chosen potential amplitude. Shrinking varkappa improves WGA19 but
worsens WGA20.

For clarity the complete smoothed physical equation at fixed h is

    T n_h=(Z_R/2)div_v^2(B_h n_h)
          +(Z_R/2)div_v^2 E_R
          +K_(Sigma_h)[L_(tail)^*mu]
          +C_(Sigma_h):D^2 n_h
          +the actual smoothed physical sources/exits. (WGA21)

Here C_(Sigma_h) is the exact Gaussian transport commutator: its xx
block is minus the symmetric xv covariance, its xv block is minus
one half the vv covariance, and its vv block is zero. The original
transport derivative still acts on the observed ORIGINAL mass n_h.
No physical source, terminal face or signed commutator has been
discarded in replacing only the small-flux term by its mean label.

WGA19--21 are a rigorous local-Aleksandrov-style interface, not a
completed estimate at h=0. A critical h^(-1) power-entropy debit does
not become integrable merely because it is multiplied by q-1. For
the normalized entropy that factor cancels. The auxiliary scale
source in WGA14--16 likewise cannot be dropped as if the row label
were fixed. Any final age integration must retain its weights and
both endpoints, and any endpoint assertion must respect the known
AVS/TIP phase-occupation singularity. In particular, no uniform
full-phase adjoint Lq bound is inferred here.

The useful gain is narrower and exact: a pointwise Gaussian
flux/carrier comparison is unnecessary for the weighted density-power
error, and the changing mean covariance label has a simple explicit
source-side scale equation. The remaining work is a valid signed or
spatially projected kinetic ledger that pays WGA20, WGA16 and all
physical/auxiliary faces at compatible costs.
