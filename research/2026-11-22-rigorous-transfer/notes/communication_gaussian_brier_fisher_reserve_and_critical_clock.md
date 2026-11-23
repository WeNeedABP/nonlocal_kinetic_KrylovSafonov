# Gaussian Brier Fisher reserve and its precise kinetic clock limitation

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **GBF35**.
Status: **proved auxiliary estimate; independent audit requested**.

The constant part of the actual full stable row pays an ordinary
Gaussian Brier Fisher reserve at a risk-dependent mark radius. This
uses a Taylor expansion of the observation kernel, not derivatives of
a rough row or of the native field. The complete receiving tails stay
present. The resulting estimate has bounded entropy first variations,
but its logarithmic reserve and loss are critical together. A calculation
below records the exact limitation of a log-power kinetic covariance
ansatz; no communication or target conclusion is claimed.

## 1. Same observed prior and literal full current

Use the actual-prior notation and hypotheses of GOC35,
`contact_gaussian_full_mark_osgood_current.md`, exact
**40c216a644e0b22bea13f30bffb996f9fdba6411**. In particular a finite
latent measure mu of mass M carries a bit I and a Gaussian center m(z).
The positive definite observation covariance is C, the jump injection
is J:R^d->R^N, and

    ||C^(-1/2)J|| <= 1/r.

The observed carrier, bit posterior, and actual Brier uncertainty are

    u(y)=int k_z(y)mu(dz),
    p(y)=int I(z)k_z(y)mu(dz)/u(y),
    B=int u p(1-p),
    D(z,y)=(I(z)-p(y))^2,
    int D(z,y)k_z(y)mu(dz)dy=B.

Assume the ORIGINAL latent even row satisfies

    0<c_*<=q(z,w)=q(z,-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

Its full frozen-label Brier current is

    Q_q=int mu(dz)int q(z,w)nu(dw)
                       int [k_z(y-Jw)-k_z(y)]D(z,y)dy.       (F1)

The original even pairing is used at zero. All the integrals have the
literal same-prior meaning established in GOC. A retained unobserved
base variable is allowed by disintegration.

Define

    F_J=int u(y)|J^T grad p(y)|^2dy,
    L=log(e M/B),       delta=L^(-1/2)                    (F2)

when B>0. Pure fibers and B=0 have their zero conventions.

Then constants c,C_0>0 depending only on the displayed structural
parameters satisfy

    Q_q >= c c_* r^(2-sigma)L^(-(2-sigma)/2) F_J
                  -C_0 Lambda r^(-sigma)B L^(sigma/2).    (F3)

Here c may be taken as |S^(d-1)|/[d(2-sigma)]; enlarging C_0 accounts
for the explicit Taylor remainder. In particular F_J is the Fisher
quantity of the SAME actual posterior and carrier in F1.

## 2. Weighted fourth Gaussian moment

Write y=m(z)+C^(1/2)xi. Under k_z(y)mu(dz)dy, xi is a standard
Gaussian independent of the latent source. Since 0<=D<=1 and its
integral is B, the same elementary argument as GOC G6 gives

    int D(1+|xi|^4)exp(delta|xi|) <= C_N B L^2.         (F4)

Indeed split at |xi|=A_N sqrt(L). On the bounded part the polynomial
is at most C_N L^2 and the exponential is at most exp(A_N). On the
complement use D<=1 and the unconditional Gaussian tail. With fixed
A_N sufficiently large, that tail is at most C_N M exp(-2L), hence
at most C_N B. No Gaussian distribution conditional on the posterior
or on the bit is asserted.

For a=C^(-1/2)Jw, |a|<=delta, the symmetric fourth-order Taylor
formula for the Gaussian gives

    k_z(y-Jw)+k_z(y+Jw)-2k_z(y)
          =(Jw)^T Hess k_z(y)(Jw)+R_z(y,w),

    |R_z(y,w)| <= C_N |a|^4(1+|xi|^4)
                                      exp(delta|xi|)k_z(y). (F5)

To verify the bound, differentiate exp(-|xi+theta a|^2/2) four times
in theta. The resulting fourth Hermite polynomial is bounded by
C_N |a|^4(1+|xi|^4) for |a|<=1, while the shifted density divided by
the original one is at most exp(|a||xi|). The paired expansion removes
the odd Taylor terms. Formula F4 therefore pays this remainder against
the ORIGINAL joint deficit D.

## 3. The constant floor gives exactly the Gaussian Fisher term

Split q=c_*+(q-c_*). For a constant row and every finite symmetric
mark region A, the exact Brier identity is

    Q_(c_*,A)=c_* int u(y)int_A
                         |p(y+Jw)-p(y)|^2nu(dw)dy >=0.   (F6)

Consequently the constant-floor marks outside |w|<=delta r can be
discarded in the favorable direction. No corresponding incoming
tail of the rough residual row is discarded with an adverse sign.

For any positive definite Gaussian covariance the exact Gaussian
Brier heat identity gives

    int mu(dz)int [tr(JJ^T Hess k_z(y))]D(z,y)dy
                                                        =2 F_J. (F7)

One verification adds a Gaussian covariance epsilon JJ^T. Its density
derivative is (1/2)tr(JJ^T Hess k_z); differentiation of the two-color
Brier functional gives F_J. The bounded first variations and Gaussian
kernel derivative bounds justify this identity for finite priors.
Equivalently integrate the heat product rule. The Fisher is finite:
its integrand is bounded after integration by the colored Gaussian
score bound C M ||C^(-1/2)J||^2. Compact-prior approximation then removes
any source moment assumption.

The original isotropic stable ball integral is

    int_(|w|<=ell) w w^T nu(dw)
          = [|S^(d-1)|/(d(2-sigma))]ell^(2-sigma) Id.

Using F5--7, with ell=delta r, therefore gives

    Q_(c_*,|w|<=ell)
       >= c_d c_* ell^(2-sigma) F_J
                 -C c_* r^(-sigma)B L^2 delta^(4-sigma), (F8)

    c_d=|S^(d-1)|/[d(2-sigma)].

For the rough nonnegative even residual q-c_*, GOC supplies

    Q_(q-c_*) >= -C(Lambda-c_*)r^(-sigma)B L^(sigma/2).

Substitution of delta=L^(-1/2) in F8 proves F3, because

    L^2 delta^(4-sigma)=L^(sigma/2).

Finite paired annuli can be used throughout and then exhausted. The
fourth-order small-mark majorant is integrable for sigma<2; GOC keeps
the full true outgoing tail and its nonnegative incoming part. No
coefficient derivative, receiver truncation, refitted row, or new
observation carrier appears in this proof.

## 4. Exact kinetic covariance absorption

This paragraph records a conditional interface, not a new actual law.
Suppose an unchanged common colored kinetic law has no interior source
or removal. In free coordinates a physical velocity jump has injection

    J_s=(-s Id,Id)^T.

For an actual Gaussian covariance Gamma(s)>0 set

    kappa_s=||Gamma(s)^(-1/2)J_s||,
    Gamma'(s)=-2a(s)J_s J_s^T.

The exact copy contribution to the Brier derivative is -2a(s)F_(J_s).
Hence F3 gives

    dB/ds >= [c c_* kappa^(sigma-2)L^(-(2-sigma)/2)-2a]F_(J_s)
                         -C Lambda kappa^sigma B L^(sigma/2). (F9)

Actual true removals or label sources must be added to this identity
with their literal signs and first variations. Brier first variations
are bounded, but their total variation cost and any time weight remain
real terms. They are not included in F9 by convention.

## 5. Why a log-power covariance does not close this bound

Write beta=sigma/2 in (0,1), tau=T-s, and z=log(eT/tau). Consider the
specific deterministic Gramian ansatz

    a(s)=theta tau^(2/sigma-1) z^(-gamma),
    Gamma(s)=2 int_s^T a(u)J_u J_u^Tdu,
    gamma>=0,
    L(s)<=K z^m,       m>0.                            (F10)

The elementary two-by-two Gramian comparison, as in FLC28, gives

    kappa^2 comparable to theta^(-1)tau^(-2/sigma)z^gamma.

For the nonnegative Fisher coefficient in F9 to follow uniformly from
the displayed bootstrap as z tends to infinity, its powers must obey

    gamma beta >= m(1-beta).                           (F11)

After dropping that Fisher, F9 bounds the logarithmic growth by

    dL/dz <= C theta^(-beta)z^(gamma beta)L^beta.

For the same log-power upper barrier to be verified from this last
inequality alone, its exponents must obey

    m-1 >= gamma beta+m beta.                          (F12)

Combining F11 and F12 would give m-1>=m, which is impossible. Changing
fixed theta and K cannot fix this exponent mismatch. This diagnoses
THIS log-power closure using F3; it is not a no-go theorem for other
covariance families, other entropy functionals, or the true full current.

In particular the tempting inference that the sigma/2 Osgood exponent
by itself absorbs the backward kinetic heat is invalid. The logarithm
lost in the positive Fisher coefficient must be included as well.

## 6. Provenance and remaining mathematical action

Read completely before deriving this note:

* GOC35, exact **40c216a644e0b22bea13f30bffb996f9fdba6411**, for the
  same-prior bounded Brier current and its full outgoing-tail optimization.
* DFG28, `research/2026-11-17-evening-continuation/notes/root_defective_gaussian_fisher_bridge_and_kinetic_clock.md`,
  exact **6c45f5ef67f64b5b5614a29d4c998a536cff4dde**, for the already
  established binary-power finite Fisher reserve and its actual kinetic
  covariance payment. Its unbounded first variations at a pure color
  and true receiving removals remain different from the Brier setting.
* FLC28 v2, `research/2026-11-17-evening-continuation/notes/receiving_fractional_score_logarithmic_covariance_closure.md`,
  exact **293c164493fe52c2a5ad313c9d32cfc1dc6e42a0**, for the previously
  established conditional log-slow clock with a different full fractional
  source-score premise. Its adverse current lacks the extra L^beta in
  F9; its successful exponent calculation cannot be copied here.
* NFS28, `research/2026-11-17-evening-continuation/notes/product_near_cap_fractional_gaussian_score_reserve.md`,
  exact **9495f8d5f316ed7a139eb4075090b355b61a8dbe**, for the restricted
  near-cap fractional source-score reserve, with its low-source term
  explicitly unpaid.

The useful new interface is F3 for a bounded-gradient entropy and a
literal original full row. A closing argument still needs a better
combined signed current, a native improvement of its logarithmic loss,
or an independent spatial communication estimate. Neither a sigma>1
corollary nor a full-target resolution is inferred from this estimate.

Identifier provenance: the initial GFR35 version is preserved exactly at
`communication_gfr_predecessor_51660a55.md`, blob
**51660a551fa2b815bedd2467fe54a3a41fae1a6a**. Only the identifier and this
provenance paragraph changed, to avoid a concurrent identifier collision.

Normalization correction after independent review: the predecessor
**68fe21e1b9de78c16173b733088006338717b1e1** is preserved exactly at
`communication_gbf_predecessor_68fe21e1.md`. Since Gamma'=-2a JJ^T
and the Brier covariance derivative is F_J per unit covariance, the
copy term is -2a F_J. This factor-two repair in Section 4 does not
change the explicitly scoped exponent diagnosis in Section 5.
