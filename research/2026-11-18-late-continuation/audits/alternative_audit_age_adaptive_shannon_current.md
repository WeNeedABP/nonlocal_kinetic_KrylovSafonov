# Independent audit of the age-adaptive Shannon current

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.

Reviewed source: `notes/root_age_adaptive_shannon_current.md`, AGE31 v1,
Git blob `17a04ece0a415d7aaea191e47235938523099775`.

Applicability extended to AGE31 v2, Git blob
`7bc93131c84e6cd1bd49d26b0595a0e4621e9e67`, after inspecting the
complete v1-to-v2 diff. Only the version header and Section 6's fixed
linear-combination/common-log-odds scope were added. This extension
was already reconstructed in Section 6 of the present audit; no
current or estimate changed. The original audit bytes, blob
`f75443b58a66f1e82858dc88c3667809b8abfa6d`, are preserved in
`versions/alternative_audit_age_adaptive_shannon_current_v1.md`.

**Verdict: NO_GAP_FOUND at the stated conditional-current scope.**
This audit does not establish the spatial sign gate AGE15 or the target
Hölder theorem. In particular, a paid signed material test is not an
estimate for absolute material variation or for transport at copied
physical receivers.

## 1. Sources and actual-law scope

I read AGE31 completely and reconstructed its use of NSH31 v2
`09a66294463a1802aef7e5267ec3742a895b5cf4` and RWT31 v3
`6e7ac0164355263ec1f7467ffa4e264466315ad6`. I had previously audited
RWT v3, RSD31 v2, and NPS31 v2, and read FSO31 v3 in full.
All priors, source measures, true velocity stops, native rows, and
receiving values in AGE remain those of that same CPB/NFC experiment.
The horizon changes only the independent observer and the entropy
functional. No original-source budget is transferred to an observer law.

## 2. Time-dependent risk and exact mass subtraction

For each fixed positive fine age, the padded slots
`A(r)+beta_i(delta(r),u)` satisfy NSH's receiving inequality pointwise
in r. The complete product identity is

    d(AM)=dot A M dt+A dS_*-A dR_*.

The explicit `dot A M` terms cancel when this is subtracted from the
time-dependent padded current. The subtraction leaves the genuine
negative measure `-A dS_*`; its singular or atomic part cannot be
discarded. AGE retains and pays this complete measure.

The risk without its mass padding is increasing in either tagged
population, with first variation between zero and `L(r)`. Consequently
its finite removal secant lies between zero and `L(r)` times the
removed weighted mass. The linear padding part cancels exactly at
the same finite secant. The argument does not assign a density to
the removal law or to a positive corner-source measure.

For fixed posterior u,

    0 <= partial_delta H(delta+(1-2delta)u) <= H'(delta).

Since delta decreases in physical time, the explicit de-noising term
is a loss. Its integral is bounded by
`m_*[H(delta(T-t_0))-H(delta(r_f))]`, hence by `m_* H(epsilon)`.
This is distinct from the physical entropy production.

## 3. Horizon payments and faces

For every physical time, including a source or removal atom, the
horizon integral of `log(H_0/(T-t))` is at most `H_0`. Tonelli
therefore gives AGE7 against the actual positive measures. The
logarithm at the smallest age is not taken outside those integrals.
These payments are uniform in the fine age after all fixed parameters
and source compacts have been selected.

At the base the observer age stays uniformly positive. The two-tag
overlap on the inherited fixed core gives AGE9; the core does not
shrink when a later fixed velocity cutoff is enlarged. At the fine
face the binary-channel entropy inequality and the full-stable Brier
face give AGE10. For every fixed positive theta, all three powers of
alpha vanish, and `H(delta(r_f))` tends to zero. No growing mass
offset has been dropped at either face.

## 4. Full-mark decoder replacement

The paired current keeps the original posterior and replaces only
the covariance label. NSH's relative second derivative bounds give
the full-mark error `C delta(r)^(-2) e_*(t)/r`.
Fubini in the genuine horizon domain yields

    integral_(r_f)^(H_0) r^(-1-2 kappa)dr
       <= (2 kappa)^(-1) r_f^(-2 kappa).

This proves AGE12 from the original ordinary-time error budget.
No native source is consumed in this replacement, and no second
fixed-stop penalty is introduced.

## 5. Weighted moving-posterior estimate

Write `B_0=A_0+Q+1` with RWT's kernel exponents. On the output compact,
the population-generator part multiplied by the score Lipschitz
bound is

    C r^(-B_0-kappa) e_*(t).

Horizon integration gives the power `B_0+kappa-1` in AGE14.
For the receiving cross, the exact RWT estimate is

    C r^(-kappa) min(1,C r^(-(B_0-1))e_*) sqrt(p_*/r).

Cauchy on the actual `(t,T)` domain and `min(1,a)^2<=a` bound its
integral by a constant times

    sqrt(theta alpha r_f^(-(B_0+2 kappa-1))).

The source and removal quotient variations, including finite secants,
cost their actual masses with multiplier `r^(-kappa)`. This is horizon
integrable. The exact outer-generator and receiving-cross tails in
RWT9 and RWT13 remain integrable with the same multiplier; no hidden
`theta r_f^(-kappa)` term is generated.

The fixed-posterior generator and the product cross use the original
test value bound `B_b(r)`, growing only logarithmically. The scalar
Young estimate is normalized by that bound, not by the norm of a
possibly cancelling backprojection. It gives a source cost
`C B_b(r)dS_*` and an error cost `C B_b(r)e_*/r`. Their horizon
integrals are respectively `C_(epsilon,kappa) theta` and
`C_(epsilon,kappa,M) alpha(1+log(H_0/r_f))^2`.

The explicit age derivative is bounded by `C kappa/r`; it costs
`C kappa alpha log(H_0/r_f)`. The selected base and horizon-averaged
fine error faces cost at most `C alpha(1+log(H_0/r_f))`. The true
receiving face is priced with the logarithmic horizon integral.
This reconstructs every term in AGE14.

## 6. Parameters and prospective scope clarification

The choices `0<kappa<1/2` and `sigma K B_0<1` imply

    sigma K(B_0+kappa-1)<1,
    sigma K(B_0+2 kappa-1)<1,
    2 kappa sigma K<1.

Thus the old polynomial floor suffices for all new errors. Fixing
epsilon, kappa, the genuine cutoff, theta, and the finite output
cutoff before the classical and alpha limits is consistent with all
constants and with the fine face. The claimed contradiction remains
conditional on AGE15.

The Section 6 proof also applies to any fixed linear combination of
the two positive-noise scores attached to either original tag. It
uses ordinary value and Lipschitz bounds, not a matching-tag entropy
cancellation. In particular the common log odds are covered at the
specified positive adaptive noise. This does not assert a uniform
zero-noise estimate for mismatched scores.
