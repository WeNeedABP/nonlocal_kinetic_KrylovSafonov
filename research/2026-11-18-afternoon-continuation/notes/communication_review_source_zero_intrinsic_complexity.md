# COM-SFI30-A1 — Review of the homogeneous intrinsic-complexity construction

Date: 2026-11-18. Reviewer: `/root/communication`. Review version 3.

## Final exact-selector correction

The authoritative corrected source is SFI30 v3,
`1744163b4e499fb4534182780e6b8bd007e0935a`, using VHC30 v4
`de5789506a5626b469f09ccf44da39394e3f965b`.
I compared both complete corrected diffs and reopened authoritative
CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d` in full.
CPB1 fixes `psi(s)=s/sqrt(1+s^2)`, not tanh. The earlier source
and my earlier review incorrectly identified the tanh variant as
that EXACT saved law. That identification is withdrawn; the old
variant's analytic proof remains valid. The corrected source uses
the actual rational psi in every row and native-clock formula.

This is a complete repair, not an assertion that the two physical
laws coincide. The original scalar coefficient and homogeneous
equation do not depend on the smoothing function. For the actual
psi, `psi'=(1+s^2)^(-3/2)` is positive and at most one, so every
global low/high-mode derivative estimate is unchanged. The exact
identity
`x-x^2/sqrt(1+x^2)=x/[sqrt(1+x^2)(sqrt(1+x^2)+x)]<=1`
for x>=0 preserves the full regularizer debit and lambda/4 clock.
For tau=31/32, `psi(S)>=tau` exactly when
`S>=tau/sqrt(1-tau^2)`. Increasing the structural C_* before the
frequency choices therefore restores every robust phase-sign bound.
Subsequently increasing n_* pays the correspondingly larger summed
forcing/inverse error; the recursive ratio conditions remain feasible.

The corrected continuous row has the same ellipticity interval and
is realized by its OWN full-mark interlacing limit. RSP and PMG are
uniform for every actual row in that interval. Their phase-refresh,
per-time Gram and intrinsic nuclear estimates therefore apply anew
to this law; no occupation transfer from the tanh law is used.
No part of this argument requires exponential selector saturation.

**Verdict for corrected SFI30 v3: NO_GAP_FOUND, including the
exact saved CPB selector.** The earlier review bytes are preserved
as `dd68f1e82ed707d5d41222f9b8b4e6ff659a8b7b`.
The detailed historical variant review follows. Its old exact-law
wording is superseded by this explicit correction.

## Historical v1--v2 variant review

**Verdict: NO_GAP_FOUND in SFI30's stated auxiliary theorem.**

Frozen source read in full:
`forecast_source_zero_future_intrinsic_radial_complexity.md`, blob
`b8ba0625d976598ec81c75a10d56182598c2826a`.
The audit assigned to me concentrated on Sections 2--4, including the
summed periodic inverse, exact original homogeneous equation, complete
native clock, plateau receivers, and uniform derivative bound. I also
checked their interface with the complete per-time Gram/nuclear proof.

Supporting sources read in full: VHC30 v3
`1c5835786ec57593809b6c46d7502da8fe4a7962`, SAR30
`8cc1992a150418414842b15addabd6b91b76966a`, and PMG30
`5bb99f78b048d57d2a53363f823396eadfda38de`.
My VHC review is `2e2501b04b177c39c429fc3f5e0033cbc2b4b0c8`.
I authored the exact original-mark RSP30 v3 input
`3981eb7e5e3cf4273c845b1ce9ba6d405eae1881`; accordingly, the present
review is independent of the SFI field construction but not an
independent review of that earlier marked lemma. Root and identity
have separately checked RSP, including its compact inner path event.

## 1. Summed inverse and uniform whole-strip bounds

VHC's Fourier inverse proof extends to r=3 exactly as claimed. On
the two main frequency bands the multiplier difference contributes
`C n^(r-3)|k-mathord{+/-}n|`; for r=3 the bound is O(1) after
the rapidly decaying cutoff coefficients are summed. The far-band
and mean-correction terms are bounded by increasing the fixed
Fourier decay order. In particular `||h_n'''||<=Cn` is valid;
it is not claimed that the third derivatives are uniformly bounded.

The three needed summed scales are distinct and all paid:

`sum c_j n_j^(sigma-2)<=C C_*n_*^(sigma-2)`,
`sum c_j n_j^(-2)<=C C_*n_*^(-2)`,
`sum c_j/n_j<=C C_*/n_*`.

They follow respectively from the ratios
`K/L_0^(2-sigma)`, `K/L_0^2`, and `K/L_0`, each strictly below
one by the stated choices. Increasing later frequency ratios only
improves them. The estimates are uniform in the FINAL number N.

The exact summed forcing F_N remains supported where cos v is
bounded away from zero. Hence `F_N/cos v`, extended by zero outside
that support, is smooth and bounded by `C C_*n_*^(sigma-2)`.
Choosing the base frequency after C_* makes the denominator in the
declared original scalar k_N positive and as close to one as needed.
The fixed distance of m from lambda and Lambda gives uniform original
ellipticity, independent of N.

The exact inverse identity gives

`L_sigma H_N=alpha^2[-c_sigma exp(m c_sigma t)cos v+F_N]`,
`TH_N=alpha^2 m c_sigma exp(m c_sigma t)cos v`.

Substitution into k_N cancels them identically at every time and
velocity. No original source, approximation error, or prescribed
single-time jet is used. The height and the complete absolute stable
curvature have the stated uniform bounds; the latter uses the full
mark estimates of each inverse, not only its plateau expansion.

## 2. The source correction changes no row or receiving difference

The selected row has the saved time profile
`epsilon(t)=alpha^2/(1+t)^2` and the fixed selected ellipticity
interval `[lambda/2,Lambda+lambda/2]`.
The exact comparison with the original scalar k_N gives

`(T+L_q)H_N<=-(lambda/4) A_H+C_reg alpha^2`.

This follows from the complete paired mark integral, the original
ellipticity bound on `m-k_N`, and `s tanh s>=|s|-1`.
The integral of `r_0=min(w^2,1)` is finite at both zero and infinity.
Subtracting `C_reg alpha^2 t` changes no second difference and
therefore no actual selected coefficient. It gives the exact
nonnegative K_N, bounded above by `C alpha^2` and below by
`lambda A_H/4`.

The RAW H_N satisfies the source-zero original equation; the corrected
height is used for the native clock. Their roles remain distinct.
Both remain positive and of size G alpha for alpha small uniformly
in N. The full-row existence procedure is the standard literal
finite interlacing above a cutoff plus unchanged additive ell-stable
motion, followed by bounded-row tightness and compact Euclidean
martingale tests. Its uniform omitted paired tail is
`O(eta^(2-sigma))`. No invariant-law or limiting uniqueness premise
is inserted.

## 3. Robust signs use all true plateau receivers

Since the closure of J lies inside J_+, choosing n_* large ensures
`v,v+w,v-w in J_+` whenever `v in J` and `w in I_j`.
For EACH inverse the leading cutoff then equals one at all three
points. Its C2 remainder gives

`|delta_w^2 R_(n_l)(v)|/w^2<=C/n_l`.

The total error is therefore bounded by `C sum c_l/n_l`, uniformly
in j, N and the actual mark in I_j. It is not a bound that silently
replaces a true receiving value by an interior source value.

The supported inverse has leading term MINUS
`c_sigma^(-1)n_l^(-2)cos(n_lv)`. Its paired second difference is
therefore PLUS
`c_sigma^(-1) [2(1-cos(n_lw))/(n_lw)^2]cos(n_lv)` after division
by w^2. Accordingly the column formed from `m-q_N`, as in the
source, has the desired positive sign on the positive cosine arc.

On I_j the own factor is at least `4/pi^2`. Its magnitude on
`|cos(n_jv)|>=0.9` dominates the lower-column sum
`c_j/[c_sigma(K-1)]` and the higher-column sum
`(4c_j/c_sigma)(K/L_0^2)/(1-K/L_0^2)`.
The slow mode is bounded uniformly in time. Choose C_* large enough
for the remaining own-mode margin to dominate it and saturate tanh
to the fixed threshold 31/32; then choose n_* large enough to pay
the summed inverse error. The factor `(1+t)^2` is positive and lies
between one and four, so it preserves these robust signs.

## 4. The global derivative sum uses two different estimates

The global column bound `|f_j|<=1` follows directly from bounded
tanh and the normalized band average. It does not depend on the
local plateau calculation.

For its derivative, when l<=j the correct bound is

`|delta_w^2 h_(n_l)'|/w^2<=||h_(n_l)'''||<=C n_l`.

Summing with c_l is at most `C c_j n_j`. For l>j, use instead

`|delta_w^2 h_(n_l)'|/w^2
       <=4||h_(n_l)'||/w^2<=C n_j^2/n_l`.

The tail sum is bounded by
`C c_j n_j (K/L_0)/(1-K/L_0)`. The slow mode is bounded, the
time factor is at most four, and tanh is 1-Lipschitz. This proves
the stated GLOBAL `C_L c_j n_j` bound independently of all future
frequencies and final N. Summing the high-mode third derivatives
would fail; the source correctly avoids that operation.

## 5. Per-time intrinsic budget interface

The global column norm, robust local signs, and derivative bound are
exactly PMG/RSP's hypotheses. Their innovation constant and fixed
short horizon depend only on the fixed plateau and selected tuple.
Choosing the next frequency after the previous ones pays the actual
projection's Lipschitz bound. The base frequency can be chosen so
the initial refresh layer precedes T_0/2; increasing a common integer
base preserves every ratio requirement and improves the summed
smallness conditions.

I checked the per-time Gram determinant and trace estimates, and the
best projection's coefficient bound. The projection at a fixed target
time is deterministic, so evaluating it at a true earlier sender is
predictable; no time derivative of its coefficients is taken.

The nuclear comparison is also correctly performed separately at
each physical time. Centering kills the deterministic radial profile;
the column projection kills any common angular feature. The Hilbert
factorization has trace norm at most BR sqrt(N), and the error has
trace norm at most `sqrt(N E_t/log 2)`. The actual innovation lower
bound gives the linear-N obstruction after squaring and integrating.
This remains valid for full-history features. It does not assume a
uniform Hilbert--Schmidt map over a time direct integral.

On the small positive bands, the actual GMR weight is at least
`M w^sigma`, so its stable-mark integral dominates the stated
logarithmic-square error. Arbitrary deterministic centering and angular
reference changes are already included in the intrinsic representation.

The theorem therefore establishes its claimed auxiliary obstruction,
with source zero and a genuine entire-strip selected law. It still has
only one near-constant color and no two separated anchors. Neither the
proper-class regularity of the original scalar kernels nor the
unrestricted target is contradicted.

## Version check against authoritative SFI30 v2

I fetched and compared the complete text of SFI30 v2, blob
`2ee67a41ec2b43a6f49b7941942b8e35a7b66b5f`, against the reviewed
version. The changes add completed source/audit citations and make
the final common integer multiplication of ALL frequencies explicit.
The latter preserves integer ratios and every recursive bound involving
`D_j/n_j`, while increasing n_* and decreasing each inverse-error,
forcing and initial-layer allowance. The same constants remain valid.
No theorem estimate or actual-law identity changed.

I also checked PMG30 v2 `9fee6962ccaf2e9264a0d6c44c5f846420d67a7e`.
It explicitly requires n_1>4 and successive ratios greater than two,
so every band is small and the bands are disjoint. This justifies
identifying the summed bandwise Jensen error with the union-of-bands
error. SFI's already stated much larger L_0 ratios satisfy this
condition. Its proof and the above construction audit remain valid.

**Verdict against SFI30 v2: NO_GAP_FOUND.**
The first review is preserved as blob
`32fd01063b23caa162a05aa1f62cd4d5ab6d691a`.
