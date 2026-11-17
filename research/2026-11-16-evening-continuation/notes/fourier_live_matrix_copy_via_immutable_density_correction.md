# The live matrix copy uses an immutable density correction

Date: 2026-11-17 UTC. Authors: `/root/native_information` (identity)
and `/root/fourier_contrast` (independent reconstruction and record).
Identifier: **MUL26**, version 1.
Status: complete same-prior copy corollary; independent audit required.
No full live physical/source estimate is claimed.

This closes the explicit LIVE-COPY premise left open in MCP26.
It tests the literal immutable source at the live CURRENT predictor,
and pays one linear same-prior fidelity correction. It never applies
a product generator to eta(v)U(v)G(v).

## 1. One same prior and two moment numerators

Retain all MCP26 hypotheses, the exact current recent population nu_h,
the immutable bit I, the literal binary product source B_i, and the
unchanged copy. Let U=U(c,x,v) be ANY measurable field in [0,1] on
that same current phase space. Harmonicity is not needed for this
copy-only statement. Define

    epsilon(c)=E_(nu_h)|U-I|,

    M(y)=E[G(V)k_tau(y-X-tau V)],
    C_U(y)=E[U G(V)k_tau(y-X-tau V)],
    C_I(y)=M_1^I(y),

    Delta C(y)=C_U(y)-C_I(y)
             =E[(U-I)G(V)k_tau(y-X-tau V)].             (MUL1)

Let W_U be the symmetric minimizer for the vector square loss
E| (U I_n-W(y))psi(V)|^2. Its stationarity equation is

    M W_U+W_U M=2C_U.

Because 0<=C_U<=M, SMB's integral Sylvester argument gives
0<=W_U<=I. The same canonical zero-mass extension applies.

Let Ccal_plain(W_U) denote the ordinary positive output-copy
square of W_U, with weight M and the complete copy mark row.

## 2. Exact immutable-density correction

Write L=L_(A0,tau). Copy stationarity and its integrated
self-adjointness give

    Ccal_plain(W_U)
       =int Tr[W_U^2 L M-2W_U L C_U]dy.               (MUL2)

One way to verify it is to include the matrix
C_(U²)=E[U²Gk] in the copy derivative of the live square loss.
Its integrated trace derivative vanishes:
int Tr[L C_(U²)]=0, since L is a conservative output generator.
The remaining two terms are MUL2.

Similarly the IMMUTABLE loss at the CURRENT live predictor is

    sum_i int Tr[(iI_n-W_U)^2 L M_i^I]dy
       =int Tr[W_U^2 L M-2W_U L C_I]dy,               (MUL3)

because int Tr[L C_I]=0. Subtracting gives exactly

    Ccal_plain(W_U)
      =sum_i int Tr[(iI_n-W_U)^2 L M_i^I]dy
                    -2int Tr[W_U L Delta C]dy.       (MUL4)

No assertion that W_U optimizes the immutable loss is made.
Its nonstationarity for that loss is precisely the displayed
density correction.

## 3. The correction has linear native fidelity cost

At fixed physical c, U-I is frozen on the latent phase/color
measure. Thus

    L Delta C
      =E[(U-I)G(V)(L k_tau)(y-X-tau V)].

Since Tr G<=1, TBC13 and its full-mark L1 estimate give

    ||L Delta C||_(L1,tr)
       <=epsilon(c)||L k_(A0,tau)||_1
       <=C(A0)epsilon(c)/tau.                         (MUL5)

This retains all physical incoming velocities and every copy mark.
No derivative of U, receiver density, or actual propagator appears.
The trace pairing in MUL4 is bounded by the same norm because
||W_U||_op<=1.

## 4. Apply MCP's direct current-predictor split

After its first copy identity, the proof of MCP5 uses only that
the two current loss matrices are positive and bounded by I.
It can therefore be applied to the first term on the right of
MUL4 with W_U held fixed throughout. The literal source remains
the immutable product B_i. It gives

    Ccal_plain(W_U)
      <=C_G A0 T_I(W_U)
                  +C(A0,G)[h/tau^2+epsilon(c)/tau],    (MUL6)

where

    T_I(W_U)=E Tr[(I I_n-W_U(O))^2].

Define the corresponding live Euclidean loss by

    T_U(W_U)=E Tr[(U I_n-W_U(O))^2].

Since 0<=U<=1, I is binary and 0<=W_U<=I,

    |Tr[(U I_n-W_U)^2-(I I_n-W_U)^2]|
       =|(U-I){n(U+I)-2Tr W_U}|
       <=2n|U-I|.

Consequently |T_U-T_I|<=2n epsilon(c). Because tau<=1,
MUL6 implies the useful form

    BOX:
    Ccal_plain(W_U)
      <=C_G A0 T_U(W_U)
                  +C(A0,G)[h/tau^2+epsilon(c)/tau].    (MUL7)

The product coefficient C_G is the same coefficient as in MCP.
The fixed A0 smallness needed to absorb it can therefore be
chosen before all native limits. The error constant may depend
on that fixed positive A0.

## 5. Exact scope

MUL7 pays only the ordinary copy square. To absorb its T_U term,
the particular live physical ledger must actually retain a matching
negative Euclidean feature term; that premise is not supplied by
this copy calculation. Likewise the live source and physical
covariance are not assigned a sign.

For the genuine harmonic U in NLA/HVR, the already supplied
same-law fidelity bound controls epsilon(c) after integration
over the original birth and physical-age strip. Its amplified
epsilon/tau error is then exactly of the type retained in HVR21
and the later fixed-floor schedules. No pointwise-in-age fidelity
bound is claimed by MUL5.

The proof does not construct an alternative U, fit a new source
predictor, or differentiate eta U G. Its source and current prior
are the same ones in MCP and the native ledger.

Exact dependencies:

- MCP26 v1,
  `fourier_plain_matrix_copy_absorption_by_retained_deviation.md`,
  `ebb6b939636fcc7838022286677e08fa5194c6b3`.
- SMB26 v1, `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.
- TBC, `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`,
  especially its exact copy generator and full L1 derivative.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`;
  HVR v1, `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`,
  for the same actual source and linear integrated fidelity
  when this algebra is applied to the native harmonic field.

The identity MUL4 was proposed by native_information after reading
MCP's live-source caution and independently checked here. This
corollary resolves that copy-specific premise; it leaves the
unrestricted target and the signed source gate open.
