# Independent audit of native hinge risk/source coercivity

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Source: HSC37, `../notes/challenge_native_hinge_risk_clock_source_coercivity.md`.
Exact audited Git blob: `b7ad61c47019505de5c6af6aaadebc68486d02f9`.
Verdict: **NO_GAP_FOUND in the stated weighted source inequality and
conditional fine-activation scope**. This is a written mathematical audit,
not formal verification or a proof of early activation.

## 1. Inputs actually inspected

Read HSC37 in full, and independently re-read the full NSC37 and NSW37
sources, exact `3c25002c75675c48ebf4cf181153d97e07787417` and
`59ca6151c39788bde28fa586a393c528bc168920`. The latter was previously
audited here at `9579fa607eb6fbcf216885d415bf23ee980454e4`.
Read the exact complete LGR37 source
`68b66e5173ba296d528dba77fa4dbf2a2f27c958`, and use the independently
audited HPE37 balanced-pair source
`988fa0496328671ae425faede1f9ee56f8c767c1` with audit
`132b081412c387b26b705eee181846295b51fede`.

The present review checks HSC's new inference from those resources;
it does not replace the separate complete-current audit of LGR.

## 2. Risk weighting gives the claimed source marginal

For the actual full hinge pair Pi_N, the pair margin is
m=P_0+P_1=2-(h_0+h_1)/L on its support. Thus 0<m<=2 and
Xi_N=m Pi_N has mass exactly F_N. With
a_i=(1-h_i/(2L))_+, the genuine decision bound |theta|<=1 gives
P_i<=2a_i. Therefore each one-slot marginal of Xi_N is bounded by

    2 K_N P_i mu <=4 a_i K_N mu.

This is a marginal domination, not an equality after pair weighting.
It is sufficient for every subsequent positive source estimate.
The factor a_i depends on the original physical source and is
independent of the separately revealed observer. Hence the source
cost is the declared J_a=sum int a_i J_i dmu. No posterior-sampled
particle history or mixed pair/action estimate is being introduced.

## 3. Reconstructed weighted compression inequality

Apply NSC's pointwise common observed-velocity Student receiver to
Xi_N. Its source error for slot i contains only that slot's own
whitened Gaussian noise. The displayed marginal domination removes
the pair restriction and integrates its polynomial noise moment
against a_i J_i K_N mu. Only then average W_N=g_N^(sigma/2).
The remaining multiplier is

    E[W_N r_v(N)^sigma]
       <=tau E[g_N^(sigma/2) Q_N^(sigma/2)]<=C tau.

The mixed moment follows from fixed-exponent Holder and CFC; no
independence between covariance statistics is needed.

For the geometric loss, Cauchy--Schwarz and the same two marginal
bounds give a uniform conditional exponential moment of both own
noises under Xi_N. CFC and Holder give its weighted version together
with the positive covariance amplitude Q_N. Jensen first controls
the conditional mean size by log(C/F_W), and then its logarithm by
log(1+log(C/F_W)). The clipping at both zero and H is retained in
Lambda_tau. This reconstructs HSC S6.

On Xi_N, f_0+f_1<=h_0+h_1<2L. Therefore 2M_W<=4L F_W,
which is precisely the height debit in S7. It is not reduced to
2L without justification.

## 4. The inverse-clock comparison is legitimate

The trial theta=0 gives F_N<=1: at each source at most one cap can
contribute, and each positive hinge is at most one for that trial.
Consequently weighted Cauchy--Schwarz gives

    Fbar^2 <=E[W_N F_N] E[W_N^(-1)F_N]
            <=F_W E g_N^(-sigma/2)<=C F_W.

The final moment is a positive conditional-variance moment, bounded
by the positive full covariance moment. It is not an association
claim or a replacement of W_N by its mean. This lower bound has
exactly the direction required to upper-bound the double logarithm
of 1/F_W by the double logarithm of 1/Fbar. Enlarging the correction
constant decreases the coercive bracket, so S10 follows with the
correct inequality direction.

## 5. Fine activation and the two-gauge conditional argument

If Fbar>=c_0 tau^p on the legal band, the double logarithm is
O(log log(1/tau)), while the unclipped native barrier grows like
log(1/tau). Once that barrier exceeds the fixed 4L term and the
displayed source-absorption threshold, S12 follows. The restriction
a_*log(1/tau)<=H is explicitly retained; the proof does not use an
unbounded logarithm after the native cap clips it.

For R_hi>=2R_lo, positivity of the larger gauge implies
Fbar_(R_lo)>=Fbar/2. Since the hinge decision and actual law are
unchanged by the height-only gauge, the complete inequality for
R_lo applies on that same interval. It yields
Fbar_(R_lo)' >=-(2C/tau)Fbar_(R_lo), whose integrated lower profile
is the stated positive power of tau. The same bound survives at a
finite positive-age first zero by continuity. The constants in
the compact-score debit are uniform over these structural R values.

If the larger gauge has already reached the fine activation band
while positive, its nonnegative complete current prevents a first
zero within that band. The argument supplies no sign information
that excludes a zero BEFORE entry. HSC states this limitation
explicitly, and taking L large really does delay entry while
improving the coarse height charge.

## 6. Conclusion and surviving obligation

HSC supplies an honest source coefficient that absorbs the complete
compact-score risk clock after native compression activates. The
Gaussian noise and observer weights are paid by the added a_i J_i
source without a posterior-action substitution. The two-gauge
argument supplies the claimed polynomial risk profile only up to
the proposed first zero.

The unresolved early-entry tradeoff remains a separate history
problem. No full native propagation, unconditional positivity, or
unrestricted target theorem follows from this audit.
