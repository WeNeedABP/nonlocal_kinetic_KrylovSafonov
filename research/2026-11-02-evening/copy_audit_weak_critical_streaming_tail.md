# Independent audit of the critical weak streaming tail

Date: 3 November 2026. Auditor: `/root/copy_current`.
Audited source: `root_weak_critical_streaming_velocity_tail.md`, VCW1--6,
blob `48f1e0c66104535c1d66842ac168ef7e06710c8b`.
Verdict: **NO_GAP_FOUND** in the stated auxiliary scope.

I reconstructed the proof independently from the original even-row
semimartingale formula, rather than treating a critical strong moment
as available. The test psi_R=R^sigma chi(v/R) has bounded amplitude,
second-difference bound C min(R^(sigma-2)|w|^2,R^sigma), and uniformly
bounded original generator. Its sign agrees with velocity. The full
weak-sigma MAXIMAL estimate pays its endpoint at every localization
time by C Lambda T, because psi_R vanishes unless |V|>=R/2 and the
bounded initial velocity is below R/4. Thus the positive product-Ito
term gives the claimed weighted tail C R^(-sigma) dx after physical
time is collapsed. Dividing the integrand by R gives weak exponent
1+sigma. No global first velocity moment is invoked.

The conditional stopping statement uses only preservation of the
predictable upper characteristics under an initial past conditioning
and a shift after a genuine stopping time. The conditional version of
the same maximal estimate follows from its compensator and martingale
proof. The product argument is uniform in the incoming position and
history. This is the same valid stopping/conditioning mechanism made
explicit in GCO5; it needs neither a strong Markov family nor a future
conditioned jump compensator. An additional genuine exit reduces the
nonnegative occupation by pathwise domination.

The layer-cake coefficient in VCW9 is correct: the boundary contribution
is C R_0^(p-1-sigma), and the integral contribution has factor
p/(1+sigma-p). The critical logarithmic weight has integrable derivative
against R^(-1-sigma), since its high-R integrand is bounded by
C/[R log(R)^(1+epsilon)]. For arbitrary fixed epsilon the weight may
need an increasing modification on a bounded initial interval; VCW
expressly permits this and the tail bound pays that interval.

For vector tails, choose the largest coordinate: pointwise
|V|1_(|V|>=R)<=sqrt(d) sum_j |V_j|1_(|V_j|>=R/sqrt(d)).
Together with |X|<=Q implying |X_j|<=Q this proves the two vector
bounds with cost C Q. The fixed independent spatial-noise version
integrates each ALREADY time-collapsed coordinate measure against a
nonnegative function of L1 norm 2Q. This is legitimate for singular
noise marginals too. Its validity does not require a density of the
noise or of the actual phase law, and does not extend to an arbitrary
time-dependent noise scale.

The note correctly separates this upper-row endpoint from the earlier
GCO/LVM collapsed occupation estimates and BPT's lower-floor pair
crossing bound. Its missing physical-time disintegration is explicit.
The endpoint alone does not give the signed current inequality needed
for the repository's unrestricted Holder target.

## Supplement: sharpness append VCW7

Checked the append-only VCW7 at the final source blob
`ed5319f3f24534a10b8318dab3a1f6f96c8ef515`; VCW1--6 are unchanged.
Verdict remains **NO_GAP_FOUND**. For the actual constant isotropic
stable row, the reflected sign of position does not alter the lower
joint profile. At each fixed t>0 and x its velocity tail is bounded
below by c_(t,x)|v|^(-1-d-sigma). Multiplication by the critical
power |v|^(1+sigma) and radial integration gives integral dr/r.
Tonelli then gives infinite local critical moment on every positive
time interval and every spatial set of positive finite measure. This
is exact endpoint sharpness within the full stable class, and has no
bearing on failure of the target Holder regularity.
