# Independent audit of the fixed broad source hybrid component

Date: 2026-11-03. Auditor: `/root/intrinsic_pairing`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** This audit is
of the frozen BRC candidate
`communication_fixed_broad_source_hybrid_component.md`, Git blob
`cc600e45c342a75c06c1314c8650d6048aba6cec`. It does not claim the
missing spatial communication or the complete research target.

The objects checked are a genuine fixed broad event channel, its full
physical future records, its positive normal vertical component in the
ORIGINAL threshold gauge, and its passage through the HGT common
observation. A positive mass-additive subcurrent of the whole mixed
current is explicitly not among the conclusions.

## BRA1. Independent actual channels and the conditioned compensator

The BRC choice gives, for every `0<|w|<B`,

    j_B(w)<=lambda/(4B^(1+sigma))
             <=(1/4)lambda |w|^(-1-sigma)<=(1/4)K(w).

NIB's tiny channel is at most `K/2`, so disjoint channel coins leave a
nonnegative residual of at least `K/4`. This is a split of actual
physical events, not the addition of an independent fictitious jump.

The two finite marked point processes have deterministic compensators
relative to the original enlarged filtration and no simultaneous marks.
The joint conditional exponential formula therefore gives a Poisson
random measure on their disjoint union; its restrictions are independent
Poisson random measures. This also proves independence of each future
tiny increment from the past physical filtration. The tiny success
likelihood martingale changes only at tiny marks or by its continuous
hazard evolution. It has no jump covariation with the broad counting
martingale. Hence the broad compensator after conditioning remains

    lambda_B dt Gamma_B(dw).

No assumption about the state-dependent physical future being independent
of the channels is needed. That future is retained as an actual record.

## BRA2. Whole-future variation, with an optional sharper rate

For a bounded measurable test on the entire source record, use the same
physical trajectory and the same genuine alive functional on both laws.
The comparison is bounded by

    ||F||_infinity [E_P N_B(J)|R_N-1|
                    +E_Q sum_broad A_pre(1-H_pre)].

The second term is exactly `lambda_B` times the missing ordinary
spacetime mass, and is at most `lambda_B tau_m`. The Cauchy--Schwarz
bound printed in BRC4 is valid.

There is a safe improvement, communicated separately to the author.
`|R_N-1|` is a function only of the tiny success event, hence independent
of the entire broad count. Since `E|R_N-1|=2 delta_N`,

    E_P N_B(J)|R_N-1|=2 lambda_B |J| delta_N.          (BRA1)

Thus the stronger right side

    2 lambda_B |J| delta_N+lambda_B tau_m

is available even with arbitrary bounded measurable actual future marks.
The frozen square-root statement is unaffected. Neither estimate
substitutes an unconditioned future at finite N.

## BRA3. Exact marked hinge, its boundary, and the RHF gauge

For each signed physical mark w,

    H_r(u,w)=(r-u-w)_+-(r-u)_+ +w 1_(u<r)

is nonnegative. Direct integration gives

    integral H_r dr=w^2/2,
    partial_r H_r=(1_(u+w<r)-1_(u<r))dr+w delta_u,
    |partial_r H_r|(R)=2|w|.                         (BRA2)

The atom cannot be discarded while a future-dependent mark is retained.
It cancels only after the uniform independent ball mark has been
projected out. That projection gives

    E_r(u)=(B-|r-u|)_+^2/(4B),
    integral E_r dr=B^2/6,
    integral |partial_r E_r|dr=B/2.

RHF uses, on `|r|<L`,

    W_L(r;u)=(1/2) integral
       [(|w|-|r-u|)_+-(|w|-|u|-L)_+] K(u,w)dw.

If `L>B`, the subtracted term is zero throughout the broad channel.
Linearity and evenness therefore identify its contribution exactly with
`lambda_B E_r(u)`. The complementary row `K-j_B` is nonnegative and
even, so its RHF coefficient is nonnegative. This proves BRC8 as an
equality of unmarked positive coefficients on the SAME ORIGINAL
threshold strip. No bounded-readout coordinate or gauge conversion
has been used.

The downward pure vertical current is normal, and so is its difference
from the whole normal current. The Euclidean vector mass of a mixed
horizontal/vertical current is not the sum of these two masses. The
candidate correctly does not infer a positive normal subcurrent in the
mass-additive sense or an ancestry decomposition.

## BRA4. Original profile fidelity, including the marked atom

Let `M_t-I` be the original square-integrable martingale difference in
BRC5, with `E(M_T-I)^2<=Delta`. Its square is a submartingale, so
predictable compensation gives

    E sum_broad |M_pre-I|^2 <=lambda_B |J| Delta.

The sum of squared broad martingale jumps is bounded by the total
martingale bracket budget, at most `Delta`; hence

    E sum_broad |M_post-I|^2
       <=2lambda_B |J| Delta+2Delta.

Adding the compensated bounded forcing term costs the stated
`T^2||f||_infinity^2`. Bounded likelihood `R_N<=2` and the predictable
restriction `A_pre H_pre<=1` preserve these estimates. This proof
requires no FPE receiving trace and remains valid for the full stable
tail.

The receiver kernel bounds are

    E_r(u)<=(B^2/2) Gamma_B(r-u),
    |partial_r E_r(u)|<=B Gamma_B(r-u).

For the marked unsigned boundary before projecting records, the interval
part has the SAME averaged density `|partial_r E_r(u)|`; it additionally
has the positive unsigned atom `(B/2)delta_u`. Thus the explicit estimates
in terms of the actual PRE/POST absolute errors are

    integral |U(r)-I| dV <=(B^2/2) e_post,
    integral |U(r)-I| d|partial_r V|_marked
          <=B e_post+(B/2)e_pre.                    (BRA3)

Cauchy--Schwarz on the bounded-mass actual source records proves BRC10.
Tests may depend measurably on the retained future, since their bounded
absolute value only reduces these positive estimates. An exit-causing
source is included with its predictable pre-alive weight, while its true
POSTdeath face remains in the complete current.

Subtracting the constant immutable label in the distributional product
proves BRC11. It differentiates the test and the current, never a merely
continuous original profile U. Threshold cutoffs add their explicit
`chi' V` face; base cutoffs add no vertical derivative.

## BRA5. Common chart passage and the exact communication limitation

For a pure vertical current, a specified measurable base map keeps r
unchanged. Threshold differentiation commutes with this push, even when
the entire original source/future record is retained. BRC4 controls both
the marked coefficient and its marked boundary before the push because
`|w|<=B` uniformly.

HGT supplies uniformly close base-map values at the common observation.
The test-location split is therefore valid for tests uniformly Lipschitz
in the base and threshold, and merely bounded measurable in the common
future record. There is no need for a Lipschitz map between the completed
charts. The limiting original-P chart has HGT's exact qualification: it
is a jointly chosen common-observation completion, not a uniqueness
claim over unrelated source-fiber completions.

For the communication statement, if the two actual PREvelocities are
restricted to `|u|<=R<B`, every output `|v|<B-R` lies in both allowed
ball intervals. The common receiver minorant is consequently

    [lambda_B/(2B)] m_i^R(dt,dx)1_(|v|<B-R)dv.

Taking the common part proves BRC12 with coefficient
`lambda_B(1-R/B)`. Projection bounds the common phase mass from above by
the corresponding unrestricted time-position common mass. A common
POSTphase component may be propagated with the same actual Markov future
kernel, retaining the source time and forgetting the immutable color
when taking physical overlap. Color-dependent later deaths must be
subtracted and are not silently synchronized.

The missing input remains a structural lower bound on that original
time-position overlap. Positive vertical mass and zero base-entropy work
do not provide it. No favorable sign of the remaining horizontal work,
no arbitrary history-tag lift, and no complete target resolution follow.

## Audit dependencies

The audit reconstructed BRC1--7 against HGT
`038f85d9f5412a958d99e8f9310c53f8ec7eed3c`, NIB
`04b48a7b0b0181166032b649127b8db50910bbad`, RLF
`9f2404ef16798de5df4142a03da419e6e3d9e74d`, RHF
`2024eac9d5d8f4123c4e51cb9cc9e58930e930b0`, BVW
`66125a0cf98f6a1cb2d527af75f5b072eef5fa71`, and BSA
`b47f539048c5fb593d1be778efe4120a487fa8d0`. These are inherited results;
BRA1 and the explicit marked-boundary formula BRA3 are direct audit
reconstructions and clarify the constants without changing BRC's scope.
