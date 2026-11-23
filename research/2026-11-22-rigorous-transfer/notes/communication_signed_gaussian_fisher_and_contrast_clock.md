# A signed Gaussian Fisher reserve and the exact contrast clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **SGF35**.
Status: **proved auxiliary corollary; independent audit requested**.

This is the sharper signed counterpart of GBF35. The new signed
fourth-order Gaussian inequality removes both logarithms from that
note's Fisher/current bound. The result gives an explicit contrast
dependence for the backward kinetic Gaussian clock, with bounded Brier
first variations. It does not by itself verify a native fine face or
its weighted true-removal debit for the unrestricted target.

## 1. Exact source inputs

Use the finite latent bit prior, positive Gaussian covariance C, jump
map J, actual posterior p, carrier u, and uncertainty B of GBF35,
`communication_gaussian_brier_fisher_reserve_and_critical_clock.md`,
corrected exact **a32f6c415f6cf5e68e66067422b66f3f0147cc26**,
audited at **7f2c85f2c6e5a2a4d5561832c7fa272e5306d111**. Let

    ||C^(-1/2)J||<=1/r,
    0<c_*<=q(z,w)=q(z,-w)<=Lambda,
    F_J=int u |J^T grad p|^2,
    D(z,y)=(I(z)-p(y))^2.

The actual full even-row current is

    Q_q=int mu(dz)int q(z,w)nu(dw)
                    int[k_z(y-Jw)-k_z(y)]D(z,y)dy,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.           (S1)

Two new source statements are used literally:

* GFR35, `challenge_signed_gaussian_fourth_order_current_remainder.md`,
  exact **efaab656ec8606be00d63b26099ed3b7bfbefa60**, independently
  audited at **ee097c89cb3a3263d479d81d62f7c222809130b4**:

      (k(y-Jw)+k(y+Jw))/2-k(y)
            -(1/2)(Jw)^T Hess k(y)(Jw)
        >= -C_0 |C^(-1/2)Jw|^4 k(y),

  whenever the whitened displacement has length at most one.
* GCS35, `contact_gaussian_signed_current_and_critical_scores.md`,
  exact **fc69b4205fd4ee37a6f6ac55bb3f653e0674971b**: the direct
  paired Gaussian identity gives, for a nonnegative even row b<=B_0,

      Q_b>=-C_(d,sigma) B_0 r^(-sigma)B.              (S2)

The latter bound also follows immediately from
exp(-|a|^2/2)cosh(xi.a)>=exp(-|a|^2/2). No independent correctness
claim is made for parts of GCS not used here.

## 2. Fisher reserve with a fixed mark cutoff

For every fixed 0<delta<=1,

    Q_q >= c_d c_* delta^(2-sigma)r^(2-sigma) F_J
       -C_(d,sigma)[c_* delta^(4-sigma)+(Lambda-c_*)]
                                                r^(-sigma)B,
    c_d=|S^(d-1)|/[d(2-sigma)].                      (S3)

To prove it, split q=c_*+(q-c_*). For the constant floor, each
symmetric mark region has nonnegative exact current

    c_* int u int_A |p(y+Jw)-p(y)|^2nu(dw).

Discard only its marks outside |w|<=delta r. On the remaining marks,
multiply the signed GFR remainder by the NONNEGATIVE original source
square D and integrate. Its error is at most

    C c_* r^(-4) B int_(|w|<=delta r)|w|^4nu(dw)
                    =C c_* delta^(4-sigma)r^(-sigma)B.

The quadratic term is exactly c_d c_*(delta r)^(2-sigma)F_J,
because the Gaussian Brier identity is

    int mu int [tr(JJ^T Hess k_z)]D = 2 F_J.

Finally apply S2 to q-c_*. This proves S3 with all original outer
receivers accounted for. The proof never takes the absolute value
of the fourth-order kernel remainder, so it incurs no Gaussian noise
polynomial or rare-output logarithm.

The estimate is meaningful for an arbitrary singular prior and latent
row indices. Finite paired annuli, the integrable signed remainder,
and the Gaussian Brier heat identity give the same legitimate limiting
interpretation as GFR and corrected GBF.

## 3. A source-free common kinetic law and its exact covariance flow

Assume, for this paragraph only, an unchanged conservative kinetic law
with immutable colors, whose original even row lies in [c_*,Lambda].
No birth, true removal, or live-label change is included in this
assumption. Such terms are restored in Section 4.

In free coordinates a velocity jump has map J_s=(-s Id,Id)^T. Set

    a_0=(2-sigma)/sigma,
    tau=T-s,
    Gamma(s)=2theta int_s^T (T-u)^(a_0)J_u J_u^Tdu.    (S4)

The exact two-by-two block inverse, as in DFG28, gives

    kappa^2=||Gamma^(-1/2)J_s||^2
              =(a_0+2)theta^(-1)tau^(-2/sigma).       (S5)

For Brier, the covariance contribution is

    (dB/ds)_copy=-2theta tau^(a_0)F_(J_s).            (S6)

This factor two is essential. The covariance derivative of Brier is
F_J per unit covariance in direction JJ^T; Gamma' is -2theta
tau^(a_0)JJ^T.

Choose theta by

    theta^(sigma/2)
      =(c_d c_*/4)delta^(2-sigma)
                                      (a_0+2)^((sigma-2)/2). (S7)

The positive Fisher term in S3 is then exactly at least twice the
magnitude of S6. Consequently there is a structural C_1=C_1(d,sigma)
such that

    dB/ds >= 2theta tau^(a_0)F_(J_s)-gamma_delta B/tau,

    gamma_delta <= C_1[
             delta^2+((Lambda-c_*)/c_*)delta^(-(2-sigma))]. (S8)

Indeed multiply the error coefficient in S3 by
(a_0+2)^(sigma/2)theta^(-sigma/2), and substitute S7. Both the
constant-floor Taylor error and the residual-row contrast are kept.

If the dimensionless contrast epsilon=(Lambda-c_*)/c_* is small,
choosing delta=epsilon^(1/(4-sigma)) (when epsilon<=1) gives

    gamma_delta <= 2C_1 epsilon^(2/(4-sigma)).         (S9)

For zero contrast, delta can instead be made arbitrarily small. This
is a statement about this auxiliary clock. Small contrast is an added
condition and is not part of the unrestricted target.

## 4. Literal sources, removals, and endpoint scope

For a killed common law, each Brier first variation lies in [0,1].
Thus an actual true removal measure kappa contributes a debit no
larger than its mass at that physical time; a signed color source
contributes no more than its actual total variation. If their combined
nonnegative debit is dD, the displayed consequence is precisely

    dB >= -gamma_delta B/(T-s) ds-dD.                 (S10)

The integrating factor is (T/(T-s))^(gamma_delta). No removal is
silently assigned a small-power multiplier. A finite-band propagation
statement follows whenever its literal weighted dD integral is paid.

When gamma_delta<1, averaging T over a fixed interval can bound the
integral of this power weight against a finite physical source measure,
because int_0^L tau^(-gamma_delta)d tau is finite. This observation
does not supply a fine-face rate, a law identity, or a way to average
a DIFFERENT source measure for each terminal T. It applies only to
one common physical population and its declared debit measure.

In a native application the exact observed prior, any actual terminal
time, the same covariance path, and the fine-face estimate must still
be matched. S8 is not an occupation-density estimate and it does not
repair the unrestricted contrast. The new signed kernel input removes
GBF's logarithmic loss, but leaves this explicit critical power clock.

## 5. Relation to prior work

DFG28, exact **6c45f5ef67f64b5b5614a29d4c998a536cff4dde**, already
establishes an exact Gaussian Fisher/kinetic-clock interface for binary
powers, with its useful small-power current factor and its different
true-removal difficulty. S3--10 are the bounded-Brier corollary of the
new signed GFR/GCS estimates. No priority is claimed over DFG's general
idea of absorbing the actual backward covariance derivative.

GBF's log-power incompatibility remains a correct diagnosis of its
weaker risk-cutoff bound only. It is superseded for the present
one-sided current by S3. The next concrete use is to test S10 against
a SAME-LAW native fine face and exact weighted removals, or to use the
all-scale native ambiguity budget to pay its critical B/tau term.
