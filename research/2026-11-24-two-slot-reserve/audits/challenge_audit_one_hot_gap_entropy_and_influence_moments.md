# Independent audit of one-hot gap entropy and positive-loss moments

Date: 24 November 2026 UTC. Auditor: /root/challenge.
Candidate: GEM38,
`notes/reserve_one_hot_gap_entropy_and_influence_moments.md`,
exact GitHub blob `89dda5e0947580561628fca950defa862ca0d020`.

Verdict: **NO_GAP_FOUND in the declared variational, entropy, Gaussian
noise-moment and canonical insertion-gradient conclusions**.
This does not certify any finite stable-current estimate, stopped-law
death payment, or complete target theorem.

This audit was performed on the full immutable remote blob after the
execution environment became unavailable. The audit itself is a new
remote artifact; it does not claim to recover a previous local version.

## 1. Exact source normalization and gap identities

I independently reconstructed the three identities in G2. Stationarity
gives N_total=k int s(1-s)dnu, so the full optimized value is
Q_car=(k+1)int(1-s)dnu. With t0=k/(k+1), b=s/t0 and Z=Q_car-M, this
gives int(1-b)dnu=Z/k. Substituting the same quantities in
I=N_total/t0^2 gives exactly

    I=M+(1-1/k)Z-k int(1-b)^2dnu.

No approximation of the source shrinkage is used. The supremum argument
for s<=t0 applies on the tagged source space as in CDF. The two tags may
have overlapping phase marginals; the posterior used here includes the
immutable tag and does not identify it with a phase partition.

Conditional power means give H>=E[b^2|Y]. Hence the source attenuation
defect is at most 2Z/k. Subtracting int b^2dnu from the exact I identity
gives the candidate's overlap bound 2Z. Pointwise O<=1 also holds:
H>=max(g0,g1), so O<=min(g0,g1)<=1. Thus the stated Jensen domain for
x log(e/x) is correct.

## 2. The binary entropy estimate is uniform in p

For 0<=r<=1/2 and p<=1/4, I checked

    r/r^p=r^(1-p)<=2^(-3/4),
    o=(1-r)^p+r^p-1 >=r^p-r.

Consequently r^p<=o/c0 with c0=1-2^(-3/4)>1/3. The first binary
entropy term is bounded by r, while the sum is bounded by
r^p log(e/r^p). Since o<=r^p and 1/c0<3, G5 follows with the claimed
constant. The endpoints use the continuous convention.

Factoring out H produces the amplitude term at most 2(1-H) and the
overlap term at most 3O log(e/O). Integrating, using the exact source
attenuation and overlap bounds, proves

    E<=4Z/k+6Z log(eM/Z)<=10Z log(eM/Z).

The candidate correctly separates the cases 2Z<=M and 2Z>M when
applying monotonicity. There is no unauthorized use of a function
outside its monotonicity interval.

## 3. Retained source entropy and literal Fisher factors

For each slot the analytic comparison measure retains the tilted
source marginal b_i^m B_i nu_i and replaces only its conditional
observation noise by the original Gaussian. It therefore has exactly
the same mass as the tilted joint measure. The sourcewise convexity
argument from CDF bounds the nonnegative source entropy term before
subtracting it. The identity

    D_sum=(1-p)E/p-S

is finite and exact; it is not a cancellation of uncontrolled
infinities. The source term S>=0 has the favorable minus sign.

The two conditional score means give the coefficient
8D_sum+4n(log2)I+4nM. Since I<=2M, the final constant 10nM is valid.
The literal original output satisfies R_o^p=t0^2 g and
c t0^2=t0. Multiplying the score estimate by c p(1-p)t0^2 and
contracting with the physical matrix gives exactly G10 and G11,
including the additive pM term in that FISHER bound.

## 4. The positive joint loss and its entropy

Weighted Young gives

    (1-p)f_i^2+p s_i^m f_i^(2-m)>=s_i^2.

Adding the other nonnegative output slot and completing
c[s_i^2+k(1-s_i)^2]>=1 proves the literal pointwise loss ell_i>=0.
Its Gaussian source mean is the actual canonical insertion gap,
and integrating the source Euler formula gives total loss mass Z.

I also checked the upper loss bound. The first term is at most 2t0,
the quadratic penalty is at most k+1, and subtraction of one leaves
at most k+2. The remaining term is precisely

    T_i=p t0 b_i^m R_i^(p-1).

Its positive logarithm is bounded by (1-p)(-log g_i)/p because
p t0 b_i^m<=1. The elementary two-case inequality
x log x<=x log(2a)+2T log^+T for 0<=x<=a+T is valid when a>=1.
Integration of T_i log^+T_i gives t0(1-p)E, with no omitted power of p.
This verifies G16.

The loss-weighted measure has mass Z. Comparing it with (Z/M) times
the original source/Gaussian joint law therefore contributes
-Z log(Z/M) to its equal-mass entropy. Applying the Gaussian moment
inequality with |xi|^2/4 gives exactly G17, including all factors four,
eight and 2n log2. Its entropy is well-defined: x log x is bounded
below, and G16 supplies the finite upper bound.

Holder on this SAME nonnegative measure gives G18. In particular
the absence of an additive pM term in this positive-loss moment is
justified; it is a different measure from the output Fisher in G11.
At Z=0 the positive loss vanishes almost everywhere, so these moment
claims extend with their zero values without normalizing a zero measure.

## 5. Canonical insertion differentiation

At a fixed inserted source phase, differentiation of the Gaussian
mean of ell_i has two possible contributions: differentiation of the
Gaussian and differentiation of the canonical source s_i(z). The
latter coefficient is

    c[pm s_i^(m-1)B_i-2k(1-s_i)],

which is zero by pm=2 and the ACTUAL source Euler equation. Thus the
claimed gradient is exactly the Gaussian noise-weighted positive loss.
The constant part of ell_i can be included because the centered
Gaussian noise has mean zero.

Cauchy--Schwarz against ell_i K gives
|Gamma^(1/2)grad h_i|^2<=h_i int K ell_i|xi|^2. At h_i=0, positivity
also makes that gradient zero. Integrating over the original tagged
sources proves G19 using G17's finite moment. No physical source
second moment is required.

## 6. Scope retained by this audit

G19 integrates gradients only at the original source measure. It does
not compare values at finite physical receivers or control the
q-weighted full stable generator there. Likewise G18 is a Gaussian
noise moment of an analytic joint loss, not a new physical receiving
measure. The candidate's warnings about source minimization, shifted
measures and unspent receiving responses are mathematically necessary
and correctly retained.

The verified additions are the uniform gap-to-output-entropy bound,
the exact retained source entropy in the Fisher estimate, and the
positive-loss Gaussian moment and insertion-gradient estimates.
