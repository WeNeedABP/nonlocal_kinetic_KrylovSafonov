# FCS37: the fixed native collar pays the large-shadow negative branch

Date: 2026-11-23. Author: `/root/established_results`.

Status: **PROVED auxiliary selected-residual estimate**. On a fixed
positive observer-age band, the high-feature, high-relative-dual
negative branch with multiplier tending to infinity has a vanishing
`p^(sigma/2)`-normalized clock. The original full constant floor,
literal copy, and favorable material sources remain unspent. The
low-relative-dual/high-price and remaining bounded-shadow branches
are not paid by this note.

## 1. Exact sources and a fixed exterior that is not an annular artifact

Use PHR37, `repair_power_curvature_sign_and_actual_headroom.md`,
blob `c3e6befa130e3be442f415fcbaa1b2b8af151597`, audited at
`b945ff9e446801fdfb5e8201d00b2f02d374c004`; SPS37,
`repair_selected_power_row_sign_and_material_slack.md`,
blob `c6d482634d11c24cb5a14405c3d8d46a8c757583`; and the actual
headroom construction KHG37,
blob `81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`, audited at
`49862a489bc5e4fa561a80753da877da69617e29`.

The native compact-cap source is GCP35,
blob `37236ccd745edc8334a58a80269949704ba4821a`, with audit
`04ac8f9f3e409dfe538f0b01737dd10fc2b86838`. Once H and the native
collar parameters have been chosen, there is a velocity radius R_H
such that BOTH features vanish whenever |v|>R_H. This radius is
fixed before p and the classical approximation stage. It is the
actual field plateau, not the outer boundary of a controlled annulus.

Write u=1-f/H for the unique active cap, d=delta_w^2 f, and
J=int |d|nu_sigma(dw)/2. At an active source |v|<=R_H, every
mark |w|>2R_H has both receivers on the common plateau. Therefore

    d(z,w)=2H u(z),        |w|>2R_H,
    J(z)>=J_tail(z)=H u(z) nu_sigma({|w|>2R_H})
                  =j_H u(z),
    j_H=C_(d,sigma) H R_H^(-sigma)>0.                 (F1)

Every one of these marks remains in the full-J source allowance,
even when it lies outside the controlled annulus. The exact constant
in F1 is the full isotropic stable tail mass; no local surrogate is used.

## 2. The same raw optimizer and the signed high-dual inequality

At the actual prior and source let Abar be the FULL raw paired Euler
coefficient, pi>=0 the active material price, and c_z the original
source capacity. The raw value and its attained multiplier are

    V(c_z)=max_(0<=r<=Q, int_E r d<=c_z) int_E r Abar dm,
    V(c_z)=lambda c_z+Q int_E(Abar-lambda d)_+dm,
    dm=nu_sigma/2.                                    (F2)

The covariance average, when present, is taken BEFORE this
optimization. Assume the declared reference/box has the exact strict
headroom

    c_z>=-Q_0 N_-^E+eta+2kappa_h J,
    N_-^E=int_(E,d<0)|d|dm,
    Q>Q_0,       kappa_h>0,       eta>=0.              (F3)

Define the genuine raw negative-mark price

    e(z)=int_(E,d<0)(Abar(z,w))_-dm.

SPS's exact signed dual calculation gives

    R(z):=pi c_z+V(c_z)
       >=[lambda(Q-Q_0)-pi Q_0]N_-^E
           +(pi+lambda)(eta+2kappa_h J)-Q e(z).       (F4)

Consequently, on the HIGH-RELATIVE-DUAL branch

    lambda>=pi Q_0/(Q-Q_0),

one retains the literal exterior credit

    R(z)>=2kappa_h lambda J_tail(z)-Q e(z).           (F5)

The signed term pi c_z has not been removed. F5 is derived from
the same shifted dual as F4; it is not a bound on a raw negative
part substituted for the full completed source.

## 3. The source-subset negative clock is essential

Use the unweighted-base power objective with k=c/p, c>=2, or
its own intrinsic-floor version. Let M=mu(1), beta=sigma/2,
0<p<=1/2, and let

    K_sigma=E_observer kappa^sigma.

A deterministic Gaussian is included by deleting the expectation.
For EVERY observer-independent source set S of mass m_S, PHR gives

    int_S e(z)dmu
       <=C K_sigma [p M+p^beta M^beta m_S^(1-beta)].    (F6)

The first term is the all-mark colored RAW negative part on d<0,
under its actual Euler weight. The second is the passive-base
negative part, obtained by combining its `p|h|^2 M` bound with
the actual sending mass bound. The set may depend on the actual
averaged multiplier or old prior; it does not depend on a separately
revealed observer realization. Thus F6 applies to the set below.

For all sources, F6 is at most C M K_sigma p^beta. The smaller
source-set mass exponent in F6 is what turns the exterior credit
into a vanishing negative clock. A pointwise bound alone would not
give that conclusion.

## 4. Exact mass localization and the vanishing high-shadow bound

Fix 0<theta<1 and a multiplier threshold L_sh>0. Let

    S_sh={u>=theta, R<0,
          lambda>=L_sh,
          lambda>=pi Q_0/(Q-Q_0)}.                    (F7)

On this set F1 and F5 imply

    2kappa_h L_sh j_H theta <= Q e(z).

Integrating the full-set version of F6 proves

    m_sh:=mu(S_sh)
       <=min{M, C M p^beta K_sigma/(L_sh j_H theta)}.  (F8)

Moreover `[-R]_+<=Q e` on this branch. Applying F6 again, this
time with its actual mass m_sh, gives

    int_(S_sh) [-R(z)]dmu
       <=C M p^beta K_sigma
          [p^(1-beta)
           +min{1, C p^beta K_sigma/(L_sh j_H theta)}^(1-beta)].
                                                         (F9)

Constants include the fixed original row boxes and strict headroom,
and are independent of the classical approximation stage and the
control annulus. The restriction to R<0 only selects the part which
could lower the total current; positive values are not discarded
and then spent elsewhere.

For a deterministic observer Gamma(t)=p Sigma(t), write

    K_sigma(t)=p^(-beta) K_*(t).

On any fixed positive-age band, K_* is bounded. Hence if
L_sh=L_sh(p) tends to infinity, F9 divided by p^beta K_sigma
tends to zero. In particular any L_sh=p^(-a_sh), a_sh>0,
is admissible for THIS branch.

For the kinetic deterministic covariance used in DGO,
K_*(t)=C_A/(T-t). The calendar integral of F9 over a fixed band
tau_f<=T-t<=tau_c tends to zero: its two displayed bounds are
constants times

    p^(1-beta)int_(tau_f)^(tau_c) d tau/tau,
    L_sh^(-(1-beta))int_(tau_f)^(tau_c) tau^(-(2-beta))d tau.
                                                         (F10)

Here H, R_H, theta, the age band and observer normalization are
chosen first, exactly as in the finite-age contradiction order;
p is chosen afterwards. No claim uniform as tau_f tends to zero
at a fixed p is made. The estimates are nevertheless uniform in
the subsequent classical stage and annular limit.

## 5. A separate exact capacity localization

Every negative signed residual has c_z<0, since c_z>=0 makes the
zero row feasible and pi c_z+V>=0. Combining this fact with F3
shows

    Q_0 N_-^E>2kappa_h J>=2kappa_h j_H u.             (F11)

The true upper cap also gives `d_-<=2H(1-u)`. Thus for any r>0,

    int_(E,|w|>=r) d_-dm
       <=C_(d,sigma)H(1-u)r^(-sigma).                (F12)

If the right side is at most half the lower bound from F11, at
least half the necessary negative capacity lies at |w|<r. This
can be written with

    r=C R_H[(1-u)/u]^(1/sigma),                       (F13)

where C depends on the fixed reference/strict-headroom ratio.
F13 is a true-cap capacity statement, not a Gaussian current
bound. At a tiny terminal age the radius in F13 need not be
subcritical for the observer, so it does not close the remaining
branch on its own.

## 6. New powered-cap laws and precise exclusions

The same exterior geometry applies to a NEW powered-cap selector
with v=u^alpha and source height 1-v, if its OWN declared reference
box supplies F3. One replaces H u by v in F1 and uses its OWN
material price, raw coefficient, and multiplier. The power objective
has exponent 2/p in v, so the PHR sign/subset estimates used in F6
apply with effective c=2. This is an application of the proved
abstract inequalities to the new law, not an identification of its
optimizer with the old one.

If that law also retains the literal birth

    B_alpha=int [u_+^alpha+u_-^alpha-2u^alpha
                   -alpha u^(alpha-1)(u_++u_--2u)]dm,

its fixed exterior contribution is exactly

    B_alpha,tail=(alpha-1)v nu_sigma({|w|>2R_H}).      (F14)

This is an additional positive resource, left unspent in F9.

FCS resolves only the large ABSOLUTE multiplier portion of the
high-RELATIVE-dual negative branch. It does not pay sources with
lambda<pi Q_0/(Q-Q_0), nor the branch lambda<=L_sh(p), nor the
low-feature source set omitted from F7. Any estimate for those
pieces must retain the actual material price and true receivers.

The fixed-collar assumption is substantive: SPO and RCS can evade
F8 only by moving their exterior plateau out with p, so j_H is no
longer fixed. Their generic static obstruction is therefore not a
counterexample to F9. The unrestricted target remains open.
