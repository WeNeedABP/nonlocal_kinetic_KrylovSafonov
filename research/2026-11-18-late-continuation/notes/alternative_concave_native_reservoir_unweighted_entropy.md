# Concave native reservoirs on the unchanged unweighted entropy law

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **CRV31**, version 1.
Status: complete proposed auxiliary current; independent audit requested.
The actual-history sign remains open.

A bounded concave function of the original folded height can be
subtracted from the unweighted PES/OES entropy. It supplies a full
native jump reserve while the posterior and physical law stay
unweighted. In the exponential example, the source contains the
complete `h Phi(h'/h)` remainder but there is no product of h with
the observer kernel. The literal receiving term is bounded and
vanishes at the original classical box limit.

## 1. Exact original-law inputs

Use the same CPB/NFC original even row, immutable bit, and ONLY
the original true classical box exit as PES31 and OES31. Sources:

- NFC31 v1, `native_common_fold_strict_curvature_near_cap.md`,
  blob `56d129073524b79e267918b34ce2af341689fe97`;
- NLA31 v1, `native_negative_fold_augmentation_of_true_entropy.md`,
  blob `3496e52bfaae51a775143461d22c7d444f065bd0`, and its independent
  audit `55121d0a30d0690c540f00a8f832dca97c2545f4`;
- PES31 v1, `alternative_periodized_true_entropy_common_material_test.md`,
  blob `210c6c8c7e9a2eee279b6496916faa87397e9b4e`;
- OES31 v2, `alternative_original_law_entropy_without_added_stops.md`,
  blob `7a0e0fe823b11deef7f60e57adfbed7641a76e51`.

Write `B=T+L_q` and use NFC's globally nonnegative fold plus its
strengthened deterministic barrier F. With `c=lambda/4` and

    A_native=A_W+integral R_fold(w)nu(dw)+A_B,

the exact inherited pre-exit inequality is

    B F<=-c A_native,
    E F(0,Z_0)<=C_H alpha+o_j(1),       F>=0 globally.    (CRV1)

It retains all opposite receivers, full marks, and any favorable
corner measure. The classical error is absorbed by the same time
barrier as in NLA. The true stopped F is a nonnegative
supermartingale with sufficient integrability at each fixed stage;
its literal large-mark growth has degree `2 alpha<sigma`.

## 2. General concave potential and complete source

Let psi be C2 on `[0,infinity)`, nonnegative, increasing and concave,
with `psi(0)=0` and finite `psi'(0)`. Fix psi throughout the complete
physical time and observer-horizon experiment. Put

    K_psi(t,z)=psi(F(t,z)/alpha),
    D_psi(a,b)=psi(a)+psi'(a)(b-a)-psi(b)>=0.             (CRV2)

The linear bound `psi(a)<=psi'(0)a` and conditional Jensen show
that the true frozen stopped K_psi is a nonnegative supermartingale.
Its complete full-mark chain formula gives the lower source density

    -B K_psi
      >=[c psi'(F/alpha)/alpha] A_native
          +integral D_psi(F/alpha,F'/alpha)q(w)nu(dw).    (CRV3)

Here F' is the literal receiving value at `z+(0,w)`. The sign of the
concave remainder is nonnegative on the right. This is an ordinary
all-mark expression: small marks have a quadratic remainder at the
fixed classical stage after the inherited Tanaka approximation, and
large marks are bounded by a constant times a linear difference of
F/alpha, whose power is integrable. No separate unmultiplied
exponential moment is used.

Let dN_psi be the expected complete positive compensator of the
decrease of the TRUE stopped K_psi, after the chosen live base t_0.
It contains the full density in CRV3 and any corner contribution.
There is no assertion that its remaining part has a time density.
If a finite-stage corner is represented by a limiting measure, the
concave monotone chain is taken in that inherited actual-source
passage; it is not inferred only from a Lebesgue-a.e. formula.

Define the live mass and positive actual receipt by

    M_psi(t)=sum_i integral K_psi(t,z)dmu_i(t,z),
    dR_psi(t)=E[K_psi(tau_j,Z_(tau_j))1_(tau_j in dt)],

using only the original cohort alive at t_0. The exact identity is

    dM_psi=-dN_psi-dR_psi,
    integral dN_psi+integral dR_psi<=M_psi(t_0)
                          <=C_H psi'(0)+o_j(1).          (CRV4)

The receiver is not reset to zero in the supermartingale argument.
Zero appears only in the live population, and its difference from
the true stopped value is exactly R_psi. If `0<=psi<=L_psi`, then

    M_psi(t_0)<=min(L_psi,C_H psi'(0)+o_j(1)),
    R_psi([t_0,H])<=L_psi P(tau_j<=H)->0.                (CRV5)

The limit in the second line is the original fixed-parameter
classical limit. For unbounded psi the receipt stays literal and
finite by CRV4; its vanishing is not asserted merely from concavity.

## 3. An unweighted full exponential jump reserve

Choose, for any fixed finite theta>0,

    psi_theta(a)=1-exp(-theta a),
    h_theta=exp(-theta F/alpha),       K_theta=1-h_theta.

Then `0<=K_theta<=1` globally and, with
`Phi(s)=s-1-log s`, direct substitution gives

    D_(psi_theta)(a,b)
      =h_theta Phi(exp[-theta(b-a)]).

Thus the complete expected native source satisfies

    dN_theta >=sum_i integral {
       (c theta/alpha)h_theta A_native
       +h_theta integral Phi(h_theta'/h_theta)q(w)nu(dw)
                                  }dmu_i(t)dt.          (CRV6)

Every prime is the original actual receiver. This is equivalently
the complete positive source of h_theta, including its favorable
corner contribution. It is integrated against the ORIGINAL
unweighted population mu_i. The source is not multiplied by an
output score and has no singular observer-age weight here.

Its complete horizon-averaged budget and receipt obey

    integral_J integral dN_theta dT
        <=|J| min(1,C_H theta)+o_j(1),
    R_theta([t_0,H])<=P(tau_j<=H)->0.                    (CRV7)

The first bound keeps both the small-theta estimate and the exact
bounded-potential estimate. Large theta concentrates this reserve;
it does not enlarge its total mass beyond one.

## 4. Exact augmented entropy and both faces

Keep the PES/OES populations `P_i` UNCHANGED. In particular they
contain no factor h_theta. Their exact true-Shannon identity is

    dE^T=[X_log+D_q-D_copy]dt-dR_E^T,
    0<=D_copy<=D_q/8.                                  (CRV8)

For epsilon>0 define

    E_aug^T=E^T-epsilon M_psi.

Combining only these two exact live identities gives

    dE_aug^T=[X_log+D_q-D_copy]dt
                 +epsilon dN_psi-dR_E^T+epsilon dR_psi. (CRV9)

No observer-feature product, mixed jump cross, changed prior,
additional physical stop, or feature-dependent posterior occurs.
The new term comes from changing the functional and has an explicit
coarse debit; it is not a source inserted into the old entropy
identity. Any live-mass contribution implicit in `K_theta=1-h_theta`
is included in the exact receiving term R_theta in CRV9.

At the original good base, the coarse entropy gap e_0 gives

    E_aug^T(t_0)>=e_0-epsilon M_psi(t_0).

For the bounded exponential potential the debit is at most
`epsilon min(1,C_H theta)+o_j(1)`. Choosing `epsilon<e_0/4`
is sufficient uniformly in every finite theta; theta need not be
small. At every fine face

    E_aug^T(T-r_f)<=E^T(T-r_f),                          (CRV10)

so the unchanged PES/OES static fine classifier still gives the
vanishing upper face. A nonnegative augmented fine value is not
needed. The original entropy receipts are exactly the previously
paid receipts. The potential receipts are favorable, and in the
bounded case also vanish by CRV5. The total new credit is at most
`epsilon |J| min(1,C_H theta)+o_j(1)`.

All statements survive the existing slow diagonal with j taken
first at each fixed stage. A different deterministic finite theta_n
may be chosen for each stage, because the bound by one is uniform;
theta must stay fixed during that stage's physical time and horizon
derivatives. No time-dependent-potential derivative is omitted.

## 5. Exact remaining obligation and relation to NLA

The original raw-decoder replacement and paid common logit test in
PES are unchanged. In particular the replacement consumes none of
CRV6 unless a later proof explicitly allocates it. A sufficient still
unproved history estimate is

    liminf_n liminf_j {
      integral_J integral_(t_0)^(T-r_n)
           [X_(log,g)^(per,P_n)+D_q^(per,P_n)-D_copy^(per,P_n)]dt dT
          +epsilon integral_J integral_(t_0)^(T-r_n)dN_(theta_n)dT
    }>=0.                                               (CRV11)

Together with CRV9--10 and the small coarse debit, this would give
the native contradiction. It is NOT proved here. The same assertion
can be written with OES's unperiodized current, retaining its distinct
material-test scope.

NLA is recovered exactly by psi(a)=a: then
`M_psi=M_F/alpha` and `dN_psi=dN_F/alpha`. The bounded exponential
choice instead retains a nonlinear jump reserve on the unweighted
posterior and has uniformly bounded true receipts. These are
different changed functionals. They may be combined only by adding
the corresponding potentials and paying their combined coarse
debit; their reserves are not independent free additions.

The useful next action is a source-sensitive comparison between the
signed spatial coefficient history and CRV6 or its exact full
compensator. Neither a one-time scalar sign, a generic finite-channel
entropy estimate, nor an off-law bridge domination has been deduced.
