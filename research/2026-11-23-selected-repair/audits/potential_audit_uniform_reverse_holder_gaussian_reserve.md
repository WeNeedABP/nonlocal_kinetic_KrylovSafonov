# Exact-version audit of the uniform reverse-Holder Gaussian reserve

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Candidate: BRH37,
`notes/root_reverse_holder_uniform_relaxed_gaussian_reserve.md`.
Exact candidate blob: `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`.
Verdict: **NO_GAP_FOUND** in the stated general-prior finite-p relaxed
Gaussian/Fisher comparison, including the unfloored case and full stable
mark lower bound. The selected source-dependent rough-row completion
remains outside this verdict.

## Independence and primary theorem

I read the complete exact candidate, its GBF37 source
`5dbd13c471136738fe1439a6da5b4061959399d9`, and PFD37
`0a41d8a227e676702e62adc39c707ef93e7b151f`. I previously supplied
algebraic checks of the incoming Gaussian affinity, the tilted
transverse conditioning, and the final uniform constant to the author.
Those shared contributions are disclosed. For this audit I reconstructed
the complete chain from B2 to B4, including the source identities and
unfloored integrability, rather than treating those prior checks as an
independent theorem.

I independently opened the original Chen--Dafnis--Paouris paper at
`https://arxiv.org/pdf/1306.2410` on 23 November 2026. The PDF identifies
itself as arXiv:1306.2410v2. Theorem 1(ii), equation (1.5), on its second
page gives the claimed lower product inequality when the Gaussian
covariance dominates the block matrix of exponent-weighted marginal
covariances. The functions may be nonnegative measurable; no Gaussian
shape or log-concavity assumption is present. The exact-version URL
with v2 failed in my reader, while the unversioned URL returned that
same v2 primary PDF. No secondary summary was used for the theorem.

## 1. The old relaxed object and source representation

The exponent `1+epsilon=2/(2-p)` equals GBF's `m/(m-1)` for m=2/p.
Thus B2 is the same independently receiving-height-relaxed current,
with the same original source measure and Gaussian decision.

With `q=p/(1-p)`, the identities `a^(1+q)=R^(-1)` and
`a^(-q)=R^p` imply, by Tonelli,

    int B A_h dnu
      =int A(y)a(y)^(1+q)a(y+h)^(-q)dy
      =int P(y)R(y+h)^p dy=I_h.

The Gaussian change of variables gives
`E_rho[a(Y+h)/a(Y)]=B(z+h)/B(z)`, with the plus sign in the
translation exactly as B2 requires. Therefore all three identities
in B6 hold. Convexity of `x^(-q)` gives `T_h<=A_h^r`, and weighted
arithmetic-geometric mean gives `j_h>=0` pointwise in the old source.
This is an analytic sourcewise positivity, not rough-row Euler
cancellation.

## 2. The reverse-Holder and entropy exponents

For Y standard Gaussian and X=Y+H with variance 1+S, the covariance
matrix minus the exponent-weighted diagonal is exactly

    [[p/2,1],[1,(1+S)/2]] tensor I_d.

At S=b/p, b>=4, both diagonal entries are positive and its determinant
is `(p+b-4)/4>=0`. The primary theorem therefore applies with
exponents `alpha=1-p/2` and one half. Since
`(1+q)alpha=1+q/2`, its two norms give B8 exactly.

I checked every subsequent exponent. Jensen gives the first B9
inequality; positive-moment monotonicity uses
`epsilon/(q/2)=2r`. Substitution of B8 gives the norm ratio to the
power `1-r`, since `epsilon+r=(1+q)r=1-r`. Jensen under the
LITERAL tilted density `a/B` gives
`log(N/B)>=[q/(2+q)]D=epsilon D`. Finally
`(1-r)epsilon=p/(2-p)^2`. These yield B11 with the displayed sign
and the retained incoming factor.

## 3. Exact affinity and uniformity in p

Ordinary Holder applied to
`(a gamma_d)^(t/(1+t))(a^(-t)gamma_V)^(1/(1+t))`
gives the affinity inequality in Section 5. Direct Gaussian integration
gives

    Z_aff^(1+t)
      =V^(dt/2)[(1+t)/(1+tV)]^(d(1+t)/2).

Squaring this proves B13, since 2+q=2(1+t). On p<=1/4 one has
`t<=1/6` and `1+tV<=7/6+2b/3`; dropping `V^(dt)>=1` gives B14
with the correct direction. The entropy norm factor is at least
`exp(pD/2)`. Together with the entropy gap, it gives

    jbar>=(3/4)c_aff[exp(pD/2)-exp(pD/4)]
          >=(3/16)c_aff pD.

The last inequality uses `exp(2x)-exp(x)>=x` for x>=0. This checks
the global large-entropy regime as well as small entropy. No clipped
entropy bound is substituted for the stated linear coercivity.

## 4. Physical conditioning and the Fisher factor

The whitening matrix gives an orthogonal physical/transverse split.
At fixed original source, the conditional Gaussian fiber has tilted
mass `gamma_perp(eta) B_(z,eta)/B(z)`. The incoming expectation is
its exact fiber average. The full `C_h/B` ratio is the same average
of fiber ratios. Convexity of the negative power makes the whole
cross term at most the average of the fiber cross terms; hence the
current is at least the average of fiber currents. This verifies B16
with the CONDITIONAL physical entropy B17, not full phase entropy.

The colored physical own-noise second moment is at most
`4D_phys+2d log(2) I`. The original-base own-noise moment with weight
`P R^p` is at most `d G_max^p M`, without any source-position moment.
The directional score difference is kappa times the difference of
those two conditional noise means. Jensen followed by
`|x-y|^2<=2|x|^2+2|y|^2` therefore yields exactly B18:

    V_L<=8p kappa^2 D_phys
             +(4d log(2)+2d)p kappa^2 G_max^p M.

The coefficients in B19 follow by solving this inequality for
`pD_phys`. In particular there is no missing factor p, kappa, or
ambient dimension n.

## 5. Unfloored norm margin and global finiteness

For every nonzero finite colored measure a bounded whitened ball
has positive colored mass. Its Gaussian contribution gives the lower
bound on A in Section 8, while P is bounded by a multiple of M.
The exponent of a in the required positive norm is

    (1-p)(1+q/2)=1-p/2<1.

Consequently the fiber Gaussian integral has a strict p/2 quadratic
margin even after fixing an arbitrary source and transverse coordinate;
their contributions are only linear terms in the physical variable.
The norm and its entropy are finite for every such fixed fiber.
The lower bound `a>=G_max^(p-1)>0` makes all negative powers bounded.

Global finiteness is obtained with the actual source integration,
not by asserting a uniform bound on each fiber. Tonelli gives
`int B A_h dnu=I_h<=G_max^p M` and `int B dnu=I<=G_max^p M`.
The nonnegative current is bounded above by `I+(1-p)I_h`, so its
Gaussian average is finite. Nonnegative source/fiber integration
then proves D_phys integrable from B16. Thus there is no hidden
infinity-minus-infinity in B2 or entropy assumption on the prior.
Zero slots and intrinsic floors are handled as stated; the uniform
estimate does not require changing a selected law in a floor limit.

## 6. Full stable marks and scope

After `s=sqrt(p)kappa w`, the stable-density/Gaussian-density ratio
is a positive constant times
`p^(sigma/2)kappa^sigma |s|^(-d-sigma) exp(|s|^2/(2b))`.
Its positive minimum occurs at `|s|^2=b(d+sigma)`. Nonnegativity
of the SAME Bcal therefore permits the all-mark domination, giving
B4 and its `p^(1+sigma/2)` mass defect. No restriction to a mark
annulus or discarded receiving tail is used.

The comparison is uniform over arbitrary finite original priors,
bounded nonnegative features, and all p in the stated band. It is
strictly stronger in scope than the earlier Gaussian and fixed critical
mixture calibrations. Its use for a constant joint physical floor is
legitimate through GBF's true-receiver lower bound. It does not bound
the remaining signed material/source and receiving terms of a
source-dependent selected rough row. The candidate keeps that gate
explicit and does not claim the unrestricted regularity theorem.
