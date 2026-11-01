# Positive-blur passage from finite revealed clock bands

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: convergence argument for the already constructed finite-band
MFC/TTH identity. Independent audit requested. This does not prove a
zero-spatial-blur current limit or a strict entropy coefficient.

## PBC1. Keep the actual law fixed

Fix h>0, lag ell>0, rational radius R>0, a compact current-time band I,
and positive spatial Gaussian variance epsilon. Fix the selected upper
q cutoff Q=Q0 ell^(2/sigma); it is constant in the physical-time
differentiations. The original physical/control law is NOT approximated.
Only reveal increasing finite q bands of its fresh selected B clock,
with sigma fields C_n(s,s+ell] increasing to C(s,s+ell]. The omitted
B events remain in the actual unobserved remaining row.

Assume the actual upper-q reduction and initial restriction used by
DBP, in particular

    sup_(s in I) E|V_s|^2<infinity.

The physical paths on the finite horizon are tight; compact initial
position support is sufficient but not necessary for the argument.
Terminal old and recent weights satisfy

    1<=G_t<=2,    0<=Z_h(t)<=G_t/h.

Use the ACTUAL terminal weights at t=s+ell in every finite-band pair.
They are not terminal weights of a separately truncated physical law.

The clock first-q sum is finite almost surely on the horizon. Therefore
the auxiliary Grams Sigma_n increase to Sigma, and their matrix tails
are bounded uniformly over (s,t) in the horizon by
`C_T sum_(omitted points)q`, which tends to zero almost surely.

Temporarily add an independent velocity Gaussian of variance delta>0,
in addition to the rational factor and spatial epsilon Gaussian. This
is only a positive-definiteness device for the finite-annulus RFS
estimates. It is removed AFTER n tends to infinity. Its elementary
extra transport correction is explicitly retained below.

## PBC2. Strong convergence of densities, derivatives, and physical fluxes

Let K_n be the common convolution kernel with covariance Sigma_n plus
the two fixed positive base variances and the rational factor. Lift
the conditional densities to the probability space of the full clock:

    m_n(y)=E[G_t K_n(y-Z_s) | C_n(s,t]],
    n_n(y)=E[Z_h(t) K_n(y-Z_s) | C_n(s,t]].

The conditioning also keeps the deterministic variables s,y. Thus
these are ordinary conditional expectations on the product space
I times the original probability space times phase Lebesgue measure.
The corresponding increasing sigma fields permit the usual upward
conditional-expectation convergence in L1.

For example, insert the full kernel K between K_n and its limiting
conditional expectation. The first error is bounded by
`E[G_t ||K_n-K||_L1]`; the second is the L1 error of conditional
expectations of `G_t K(y-Z_s)`. Gaussian covariance convergence and
translation continuity of the fixed base kernel make the first error
tend to zero, dominated by 2G_t. The second tends to zero by the
upward theorem. Therefore m_n,n_n converge in joint L1 to the actual
full-future-clock densities m,n.

The same proof applies to their spatial and velocity derivatives.
Derivatives can be placed on the fixed spatial Gaussian or rational
kernel, whose L1 derivative norms are finite. They remain convolution
contractions after the additional random Gaussian observation.

The actual physical velocity fluxes are

    J_m,n=E[G_t V_s K_n(y-Z_s)|C_n(s,t]],
    J_n,n=E[Z_h(t)V_s K_n(y-Z_s)|C_n(s,t]].

Their joint L1 convergence follows by the same argument with the
integrable dominating variable C_h|V_s|. This is convergence of the
ORIGINAL physical velocity flux, not a noise-flux surrogate.

The cap n_n<=m_n/h holds throughout. The base kernel is bounded, so
m_n and n_n are uniformly bounded pointwise by constants depending
on epsilon,R,h. The limiting old density is strictly positive, since
G_t>=1 and the common base kernel is everywhere positive. After a
subsequence, densities, derivatives, fluxes and ratios consequently
converge almost everywhere on the product space.

## PBC3. Entropy and current products converge, not only their factors

On the cone 0<=n<=m/h, the perspective m psi(n/m) has bounded first
derivatives, with bounds depending on h. It is therefore Lipschitz
there, and the L1 density convergence gives

    F_n(s)=E H(m_n,n_n) ->F(s)=E H(m,n)
                                                   in L1(I). (PBC1)

For current convergence define

    u_n=J_n,n/n_n-J_m,n/m_n,
    a_n=grad_x log(1+n_n/m_n),
    p_n=n_n u_n.a_n.

On zero recent density set the current to zero. Conditional Jensen
and n_n<=m_n/h give a uniform bound

    integral_(I,clock,y) n_n |u_n|^2
        <=C_h integral_I E[G_t |V_s|^2]ds<infinity. (PBC2)

For every finite k, the independent epsilon spatial Gaussian and
conditional Jensen give

    integral n_n |a_n|^k<=C_(k,h,epsilon).          (PBC3)

One direct proof writes the scores of m_n and n_n as posterior means
of the base Gaussian noise divided by epsilon. The new score has
its usual Gaussian k-th moment under n_n; the old score under n_n
is bounded using n_n<=m_n/h. The gradient of log(1+r) is a bounded
multiple of the difference of these two scores. The constants are
uniform in n, delta, and the extra clock covariance.

For any 0<eta<1, Holder on the measure n_n ds dP dy gives

    integral n_n |u_n a_n|^(1+eta)
      <=[integral n_n|u_n|^2]^((1+eta)/2)
        [integral n_n|a_n|^(2(1+eta)/(1-eta))]^((1-eta)/2).

The uniform pointwise bound for n_n converts this to an L^(1+eta)
bound for p_n with respect to ds dP dy. To control spatial tails,
the same Holder estimate with an extra indicator uses the tightness
of the observed new measures. Their averaged tails are uniformly
tight: the original path is tight on the finite horizon, the extra
clock noise has uniformly bounded second moment, and the base/rational
noises are fixed. A further Holder factor bounds the current tails
by a positive power of that vanishing new mass, using PBC2--3 and
slightly smaller eta if needed.

Thus the currents are uniformly integrable and tight on the product
space. Their almost-everywhere convergence proves

    P_phys,n ->P_phys in L1(I).                    (PBC4)

The same reasoning removes the temporary delta Gaussian at fixed
epsilon after the full clock has been reached. No spatial-score
estimate uniform as epsilon decreases to zero is asserted.

## PBC4. Finite-band error bounds and the inverse-Gram qualification

The finite-band future-only identity must be the one with the actual
deletion/survival term in FCB, not a fixed full-horizon-label identity.
At its proved positive-parameter level, PRV and TSO give their uniform
integrated Palm and state budgets for every selected subband. The
remaining row retains the same lower floor and the selected/REST
density ratio is uniformly bounded.

One must NOT assert DGI inverse-Gram bounds uniformly over finite
bands without a base covariance: the finite clock can be empty. This
is why delta>0 was added before taking this limit. For fixed epsilon,
delta, every inverse is bounded. The full covariance matrices increase
in n, so their inverse directional forms decrease to those of the
full covariance. Dominated convergence therefore passes the RFS
heat-perturbation quantities E A_n^alpha to their full-clock values.

For the Gaussian-current trace factor, bound its numerator by the
full future velocity covariance plus delta I, while its inverse
spatial block decreases in n. Dominated convergence at fixed
epsilon,delta then gives the full-clock trace bound. After n tends
to infinity, the genuine lower-active Gram has DGI's inverse moments.
RFS consequently gives the C K_ell/ell bound as delta decreases to
zero, with K_ell<=C min(ell/h,1). The contribution of delta in the
velocity-covariance numerator vanishes by these inverse moments.

Equivalently, the eventual finite-n bound may depend on how far n
must be taken for the chosen epsilon,delta; a uniform starting index
as the base blur vanishes is neither needed nor claimed. Only the
limsup of the finite-band error norms is used in the successive limit.

The static delta velocity Gaussian has its own transport commutator.
It is a covariance delta times a mixed spatial/velocity relative
Fisher term. Rational velocity scores and the fixed epsilon spatial
score bound pay its integrated absolute value by
`C_(h,R,epsilon) delta`. It is included in the finite-band error and
vanishes when delta is removed. Thus adding this device does not
silently alter the current identity.

## PBC5. Distributional passage of the time identity

Suppose the finite-band FCB/TTH identity, after its PRV/TSO/RFS
decomposition, is written against smooth compactly supported time
tests as

    P_phys,n=d_s F_n+F_n/h+E_n.

After the successive limits above its signed error measures have
limsup total variation at most C_I/h. Extract a weak subsequence of
those measures. PBC1 and PBC4 pass the other terms strongly, while
`d_s F_n` converges distributionally simply because F_n converges in
L1. Hence the actual full-future-clock family satisfies

    P_phys=d_s F+F/h+E,
    ||E||_TV(I)<=C_I/h.                            (PBC5)

This is a distributional chain-rule passage, not an interchange of a
pointwise derivative with a limit. It is sufficient to use a signed
Radon error measure; no absolute-continuity assertion about a weak
limit of error densities is needed. If endpoint values are used, take
the resulting BV representative or retain smooth time cutoffs.

The construction starts from the justified finite-band moving-label
identity and keeps the original adapted law, actual terminal weights,
and common future-only observation throughout. It does not repair a
finite-band identity missing its deletion Jensen term. FCL separately
identifies the fixed-h entropy diagonal. Neither PBC nor FCL proves
convergence of P_phys as epsilon tends to zero or a coefficient
strictly below one in PBC5.

## PBC6. Good lag slices suffice; a cutoff is not chosen circularly

If the finite-band weak time proof supplies a W1,1 identity on the
(s,t) triangle, its restriction to t=s+ell is initially valid for
almost every ell, by absolute continuity on lines. One must not infer
every prescribed diagonal slice solely from that Sobolev statement.

For an entropy diagonal sequence, this causes no loss. Choose a_j->0
and FIRST fix Q_j=Q0 a_j^(2/sigma). For this fixed cutoff, take the
countable intersection of the good-lag sets for all finite bands and
temporary positive variances in the chosen removal sequence. Select
ell_j in [a_j,2a_j] from that full-measure set. The comparison between
Q_j and ell_j^(2/sigma) is uniform, so every RFS/DGI constant used
above remains uniform. The passage is then made at each such ell_j.

FCL identifies the fixed-h entropy diagonal along every sequence of
these lags. No cutoff derivative, assumed all-lag trace, or selection
from an uncountable intersection is needed. If an application proves
additional lag continuity, it can extend the identity further, but
that extension is not required for this limit construction.
