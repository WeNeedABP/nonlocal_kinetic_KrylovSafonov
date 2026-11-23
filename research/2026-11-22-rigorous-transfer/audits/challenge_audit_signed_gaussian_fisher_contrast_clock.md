# Independent audit of the signed Gaussian Fisher reserve and contrast clock

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Source inspected in full:
`../notes/communication_signed_gaussian_fisher_and_contrast_clock.md`,
exact blob **144ecb4610425a0fbb61dff2f32cc7a01dec2863** (SGF35).
The corrected GBF35 source, exact
**a32f6c415f6cf5e68e66067422b66f3f0147cc26**, was also read completely.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** No edit is
requested. The auditor contributed GFR35 and independently audited GCS35;
this is an independent reconstruction of SGF's combination, covariance
normalization, and source accounting, not an independent origin claim
for all its ingredients.

## 1. Literal same-prior current and the Fisher reserve

For the original latent source square
`D(z,y)=(I(z)-p(y))^2`, one has `D>=0` and
`int D k_z dmu dy=B`. Thus the signed lower Gaussian remainder from
GFR may be multiplied by D without changing its direction. Integrating
its quartic error over `|w|<=delta r` gives exactly an error bounded by

    C c_* delta^(4-sigma) r^(-sigma) B.

For a constant row and any symmetric mark set, changing the receiver
variable in the incoming term yields the exact nonnegative current

    c_* int u(y) int |p(y+Jw)-p(y)|^2 nu(dw) dy.

Consequently discarding the outer part of this CONSTANT floor is legal.
The quadratic term has a factor one half from Gaussian Taylor expansion,
while

    int dmu dy tr(JJ^T Hess k_z) D = 2 int u |J^T grad p|^2.

These factors cancel. The angular stable integral is
`[|S^(d-1)|/(d(2-sigma))](delta r)^(2-sigma) Id`, so the coefficient
`c_d c_* delta^(2-sigma) r^(2-sigma)` in S3 is correct.

The nonnegative residual row is bounded by `Lambda-c_*`; GCS's direct
signed paired-kernel bound applies to precisely that residual, including
all outer receivers. This proves S3 without replacing the actual prior,
discarding an adverse tail, differentiating a rough row, or estimating
the absolute fourth-order remainder. The Gaussian heat identity and
finite paired-annulus exhaustion are legitimate for finite singular
priors, by their uniform kernel derivative bounds and compact-prior
approximation as stated in corrected GBF.

## 2. Exact Gramian and the factor two

Let `a=a_0` and `tau=T-s`. In the basis consisting of the spatial
direction and `J_s`, write `t=u-s`. The scalar block Gramian is

    2 theta [[A2,-A1],[-A1,A0]],
    A0=tau^(a+1)/(a+1),
    A1=tau^(a+2)/[(a+1)(a+2)],
    A2=2 tau^(a+3)/[(a+1)(a+2)(a+3)].

Its determinant before the factor `2 theta` is

    A0 A2-A1^2
       =tau^(2a+4)/[(a+1)(a+2)^2(a+3)].

The inverse entry in direction J_s is therefore

    A2/[2 theta (A0 A2-A1^2)]
       =(a+2) theta^(-1) tau^(-a-1).

Since `a+1=2/sigma`, S5 follows. The covariance derivative is
`-2 theta tau^a J_s J_s^T`. A unit covariance increment contributes
`F_(J_s)` to Brier, so the copy contribution is exactly
`-2 theta tau^a F_(J_s)`, as in S6.

With S7, the positive current coefficient equals `4 theta tau^a`.
After subtracting the copy, the retained coefficient is
`2 theta tau^a`. Substitution into the error gives

    C(d,sigma) [delta^2
       +((Lambda-c_*)/c_*) delta^(-(2-sigma))]/tau.

Thus S8 and its optimization
`delta=epsilon^(1/(4-sigma))` are correct. The assertion `gamma_delta<1`
requires sufficiently small contrast; no such restriction is imported
into the original target.

## 3. Actual sources, removals, and the endpoint limitation

The Brier functional of two nonnegative color densities has first
variations `(1-p)^2` and `p^2`, both in `[0,1]`. Actual removal is
therefore debited by its true mass, and a signed source by its total
variation. The stated integrating factor
`(T/(T-s))^gamma_delta` has derivative
`gamma_delta/(T-s)` times itself, exactly canceling the negative clock
term in S10.

For `gamma_delta<1`, terminal-time averaging of this weight is integrable
against ONE fixed physical debit measure. This does not justify
averaging a different killed law, source, or observation prior for each
terminal T. The source states that restriction explicitly. It also
does not provide a fine-face rate: an uncertainty merely tending to zero
need not beat the critical power weight.

## 4. Scope retained after audit

SGF supplies an explicit bounded-first-variation Fisher/current clock.
It improves the earlier logarithmic Brier estimate using a signed
Gaussian calculation. The native fine face, weighted true-removal
budget, and one-law compatibility still need to be supplied before any
target implication. No generic occupation-density theorem, arbitrary
contrast closure, or full kinetic Hölder conclusion follows from this
audit.
