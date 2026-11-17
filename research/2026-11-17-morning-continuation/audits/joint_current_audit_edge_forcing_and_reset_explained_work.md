# Independent audit of all-row edge forcing and actual reset explained work

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Candidates:

- AEF27 v1, `notes/audit_pressure_all_row_product_edge_slope_forcing.md`,
  blob `97a50ec115474ca59abfadb841f097d490a2ad16`.
- REB27 v1, `notes/audit_pressure_reset_work_controls_explained_risk.md`,
  blob `fc6561c49358e3267b8621de742058f903e88f59`.

**Audit result: NO_GAP_FOUND in either written auxiliary statement.**
Neither supplies the missing positive-time communication or noise-boundary
estimate. This is written mathematical review, not formal verification.

## 1. AEF27: exact right trace and bounded binary correction

At the genuine product birth, the full velocity receiver is independent
of the original (X,I) and of the added noise. Thus the current conditional
mean velocity, color/velocity covariance, slope, and pressure H_j vanish
at EVERY output. The velocity covariance is the fixed Sigma_eta. Spatial
derivatives of the identically zero edge fields vanish as well.

I substituted these identities into the full SLO6 equation, retaining the
arbitrary base-dependent natural row. The only remaining collision term
is E_y[(I-p)L_Q V], which is exactly the covariance of I with the receiver-
averaged force ell_eta(s,X). The full natural linear-growth bound for
L_Q V gives its structural boundedness after eta integration. Binary
conditioning then gives f=r(ell_1-ell_0) and |f|<=2 C_0 r, with no color-
mass division loss. This reconstructs AEF5--6 and their signs.

The elementary inequality |a+b|^2>=|a|^2/2-|b|^2 gives AEF7, using
r^2<=r/4. Dividing the pointwise inequality by r gives AEF8 with the
stated different correction constant. The Student score gives
|grad p|<=C_epsilon r, so both weighted integrals are finite at a fixed
positive width. The log-odds formula is exactly grad p/r.

The right-generator-trace scope is explicitly retained. At a fixed smooth
NLA stage, bounded copied-kernel derivatives and a strict third-moment
margin justify the copied moment trace by localization and uniform
integrability. The candidate does not pass this derivative through the
rough-row weak-law limit and does not claim a structural time interval
on which its initial size persists. Birth disintegration is performed
at the genuine product edge and integrated with its actual finite mass.

For q=1 the centered eta receiver is invariant, so ell_eta=0 and the
formula reduces to the previously established product-birth forcing.
For general rows the force correction remains exactly as stated.

## 2. REB27: complete reset bracket and explained-risk identity

For the actual centered eta reset, direct integration gives

    Gamma_reset(V)=a_*[C_eta+V V^T].

Conditioning (b dot V)^2 on the current observation separates it into
b^T Sigma b+(b dot mu)^2. Adding the fixed receiver covariance term
therefore gives all THREE nonnegative summands in REB1, with the exact
rate a_*. Affine orthogonality gives K_aff=B-R. Since the reset bracket
is a nonnegative component of the full row bracket, REB2 follows with
no inverse covariance or observation-width constant.

The projected-feature version follows by applying the same calculation
to PV consistently. The stated centered-receiver premise is essential
for the displayed square with mu; a noncentered receiver changes that
square to the difference from its mean. No full receiving tail is
discarded.

The ordinary color-continuity formula for B' has the sign already
reconstructed in SEP. The note correctly declines to count this same
work twice, to turn the b pairing into new spatial coercivity, or to
pay a product-edge boundary flux when b=0.

## 3. Provenance and limits

The SLO/SEP identities used here were authored by this auditor and have
their own independent SLO review; this is an independent check of the
NEW AEF force correction and REB reset decomposition, not another
independent audit of SLO. Exact inputs include SLO27 v1
`678d7bdfc3a702ec8bba83f0303fa0d83488ab94`; NVR26 v2
`3201ef28484914371134c38004d526e36dec8ffa`; NLA v2
`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`; BAM27 v1
`411ff2a60d1f636cd59959d7b51bb281222bd43a`; and ZAF26 v2
`d2c5c15fb8a85feff665ae64adb598835bb55ad9`.

The all-row derivative is a genuine edge input, and the reset work pays
the exact affine-explained Brier component. Their positive-age and
zero-noise use points remain separate obligations, as the candidates say.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
