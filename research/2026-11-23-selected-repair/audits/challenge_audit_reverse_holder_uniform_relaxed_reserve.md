# Audit of the uniform finite-p reverse-Holder reserve

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Identifier: audit of **BRH37**.
Source: `../notes/root_reverse_holder_uniform_relaxed_gaussian_reserve.md`.
Exact source blob: `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`.
Verdict: **NO_GAP_FOUND in B3--B4 and their stated general-prior relaxed scope**.

## 1. Independence and exact claim

I read the complete frozen source and independently reconstructed its
exponents, Gaussian covariance test, conditional physical disintegration,
source integration, and full stable normalization. I had contributed the
Gaussian-affinity simplification during development and authored GBF/PFD.
Those contributions are explicitly disclosed: this is an independent
verification of the complete frozen proof, not an independent discovery
of every ingredient.

The result is a uniform finite-p bound for the independently relaxed
constant-row object B2, with arbitrary finite original prior and bounded
nonzero feature. It does not prove the complete selected rough-row current.

## 2. The exact current and its source disintegration

For q=p/(1-p), the identities

    a^(1+q)=R^(-1), a^(-q)=R^p,
    epsilon=q/(2+q), r=(1-p)/(2-p)

are exact. Changing variables in the Gaussian convolution gives
`E_rho[a(Y+h)/a(Y)]=B(z+h)/B(z)`. Tonelli then gives both old mass
`int B dnu=I` and incoming mass `int B A_h dnu=I_h`. Thus B6 represents
the same original B2, without a changed prior or a refitted posterior.

For each source, convexity of x^(-q) gives `A_h>=T_h^(1/r)`.
Weighted arithmetic-geometric mean consequently proves `j_h>=0` even
before averaging physical marks. This positivity belongs to the analytic
disintegration. Multiplying it by a source-dependent physical row would
not reproduce that row's original base incoming term; BRH does not make
that invalid inference.

## 3. Primary reverse-Holder theorem checked directly

I independently opened the primary arXiv paper:

Wei-Kuo Chen, Nikos Dafnis, Grigoris Paouris, *Improved Holder and reverse
Holder inequalities for correlated Gaussian random vectors*,
arXiv:1306.2410v2, Theorem 1(ii), equation (1.5), pp.1--2.

https://arxiv.org/pdf/1306.2410v2

The statement applies to arbitrary nonnegative measurable functions when
the joint Gaussian covariance T dominates the block diagonal matrix of
chosen exponents times marginal covariances. There is no evenness,
log-concavity, or bounded density assumption. Here the covariance
difference is exactly

    [[p/2,1],[1,(1+S)/2]] tensor I_d.

Its determinant is `(p+b-4)/4>=0` for S=b/p and b>=4. The functions
are `a^(1+q)` and `a^(-q)`; exponents `1-p/2` and `1/2` produce exactly
`N^(1+q)(E_X a^(-q/2))^2/B` in B8.

The subsequent Jensen and positive-moment monotonicity directions in B9
are correct. In particular epsilon<q/2 and the relevant power is
`2r=2/(2+q)<1`. The cancellations
`epsilon+r=1-r=(1+q)r` yield the displayed `Abar^r(B/N)^(1-r)`.
Renyi monotonicity here needs only Jensen under the actual density
`a/B`: `log(N/B)>=epsilon Ent(rho|gamma)`.

## 4. The incoming factor supplies linear entropy coercivity

Ordinary Holder applied to `(a gamma)^(t/(1+t))` and
`(a^(-t)gamma_V)^(1/(1+t))`, t=q/2, cancels the a powers. I obtain

    Z_aff^(2+q)=V^(dt)[(1+t)/(1+tV)]^(d(1+t))

with V=1+b/p, agreeing with B13. For p<=1/4, t<=1/6 and
`1+tV<=7/6+2b/3`, so B14 is a genuine positive uniform lower bound.
The remaining exponents satisfy `(1+q)epsilon>=p/2` and
`p/(2-p)^2>=p/4`. Hence retaining the incoming factor in B11 gives

    jbar >=(3/4)c_aff(exp(pD/2)-exp(pD/4))
          >=(3/16)c_aff pD.

This is a linear entropy bound for all finite D, not only a small-entropy
or bounded-deficit argument. No covariance sharpening beyond its valid
determinant range is used.

## 5. Physical rank, actual noise, and Fisher

After whitening, the physical columns divided by kappa are orthonormal.
Conditioning the independent transverse Gaussian coordinate gives the
actual transverse weight `gamma_perp B_fiber/B`. Incoming terms average
exactly with this weight. The convolution ratio does too, and convexity
of x^(-epsilon) bounds the full cross above by that same weighted average
of fiber crosses. Therefore B16 pays the conditional physical entropy
B17; it does not substitute the larger full phase entropy.

The Gaussian entropy test at parameter 1/4 gives the physical own-noise
moment at most `4D+2d log2`. Source integration converts it to the actual
colored posterior noise moment. The true base posterior noise has total
weighted second moment at most `d G_max^p M`. Jensen and the squared
triangle inequality then give exactly

    V_L <=8p kappa^2 D_phys
            +(4d log2+2d)p kappa^2 G_max^p M.

Solving this for D_phys yields B19's constants. All moments used here
are Gaussian observation-noise moments, not assumed source-position
moments.

## 6. Unfloored integrability and all stable marks

A bounded ball with positive colored mass provides the lower Gaussian
bound on A. Since P is bounded above, `a^(1+q/2)` has quadratic growth
coefficient `1-p/2`, strictly below the Gaussian threshold. This remains
true on every fixed physical fiber and at every fixed source. It proves
finiteness of B, N, and each fiber entropy without a positive lower bound
on the original feature. The positive lower bound
`a>=G_max^(p-1)` controls its negative moments.

An individual incoming expectation may initially be extended-valued, but
its original source integral is I_h<=G_max^p M. The pointwise analytic
positivity also bounds the cross by these finite positive masses.
Consequently the combined Gaussian current is finite, all inequalities
pass under Tonelli, and the entropy is integrable as a conclusion. There
is no subtraction of infinite signed terms.

The full stable density dominates a fixed multiple of
`p^(sigma/2)kappa^sigma` times the broad Gaussian mark density. After
rescaling, the ratio has its positive minimum at
`|s|^2=b(d+sigma)`. Since Bcal is nonnegative, this gives B4 with error
`p^(1+sigma/2)kappa^sigma G_max^p M`. No small-mark truncation or omitted
tail is needed. Constants remain uniform for the intrinsic-floor feature
and its zero-floor specialization.

## 7. What this audit does not transfer

The result settles the defective relaxed Gaussian/Fisher comparison at
all finite p<=1/4, including rare and nonbinary source features. It is
consistent with GRD's failure of an undefective comparison, whose Fisher
can lie entirely at the displayed defect scale.

The exact original constant joint floor dominates the relaxed object.
An actual source-dependent rough row has additional signed material,
source-price, and receiving terms. Their unrestricted `o(p^(sigma/2))`
payment on one native selected law remains necessary. BRH does not negate
SPO's selected static p log(1/p) example or prove the target regularity.
