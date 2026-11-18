# Correlated broad observation patterns for every true Rényi receipt

18 November 2026. COP29 v1. This gives arbitrary fine exponents for the full original Euler or Rényi receiving populations at any fixed power in (0,1), including the regime k times that power is arbitrarily small. The trajectories retain their original conditionally independent physical laws. Only an extra observation displacement uses a common subset draw. The coarse and intermediate signed losses remain open.

## 1. Observer and unchanged stopping rule

Use OTR29 v2 with floor(k/2)+1<=t_*<=k, q=k-t_*+1. Require n=2t_*-k-1>=4. Put l=t_*-floor(k/2). On each cap band the true tuple at a positive-time receipt has a unique failing block b and exactly q-1 previously failed blocks S not containing b. At least t_*-1 other blocks are individually good. The opposite surviving patterns all have at least t_* good blocks. The OTR29 time-zero convention and its whole original mark law apply.

Use either the positive Gaussian core in GTR29 or another centered normalized core with the following three checked properties in the free chart and the physical time under consideration, z=-log(h)/σ.

1. The core observed density of any original one-block status is at most C exp(C_0 z)R(y). Its convolution with R has the same bound. The good broad observed density is at least cR(y); R is GTR29's fixed broad reference density.
2. For every fixed A<infinity, at all sufficiently fine z each ordinary good core observation has mistake mass <=C_A exp(-Az) under the same separated-source decoder for both colors. This includes its true independent noises at each physical time.
3. A frozen independent free-chart broad translation can be included as latent population when using the particular physical current proposed in an application. This is true at any fixed floor for a current admitting the stated shifted submeasure and its positive moment. The probabilistic estimates below use only (1) and (2).

The Gaussian satisfies (1) and (2) by GTR29. Also R(y-u)<=C(1+|u|)^L R(y) by the explicit polynomial rho in its construction. Hence for an all-moment normalized kinetic core, the same unit-ball upper argument works whenever its in-scale log-translation bound yields the requisite local-volume-to-pointwise comparison. No Gaussian-specific PDE comparison is claimed for a different core.

Choose M>0 and a latent subset B of the k observation indices. Independently of the original bit and all trajectories, give B probability pi_B=w_B/Z with

    w_empty=1,       w_B=exp(-M z/2) if |B|=1,       w_B=exp(-M z) if |B|>=2,
    Z=sum_B w_B,     1<=Z<=2^k.                                      (1)

Conditional on B, noise is independent across slots: a slot in B receives the core plus an independent broad R displacement, and any other slot receives just its core. The same law is used on each color and every true receipt. B is not observed and is integrated out in the posterior. In particular this is not a change of original prior or a relabeling of the physical paths.

Write w_(i,S,B,j)(y_j) for the observed original good or failed density in block j under its indicated core/broad choice. The unnormalized surviving color measure is

    P_i=p_i^prior sum_B pi_B sum_(|S|<q) product_j w_(i,S,B,j).         (2)

No status is renormalized.

## 2. The exceptional slot is always allowed to broaden

For a positive-time true receipt indexed by (i,b,S,B), lower-bound P_i by its term with the same previously failed S, with b required good, and with observer pattern Bplus=B union {b}. Every other status and observer in this denominator term agrees exactly with the ordinary receiving factors. The only changed slot is b, whose denominator now has the broad lower bound cR(y_b). Testing the odds to any power 0<r<1, expanding the opposite sum by subadditivity, and integrating the actual receiving distribution gives a term for each opposite (S',B') dominated by

    C^k exp(r C_0 z) [pi_B pi_(B')^r / pi_(Bplus)^r]
       product_(j!=b) int w_(i,S,B,j)^(1-r) w_(1-i,S',B',j)^r .      (3)

The prior ratio and the fixed one-block comparability constants are included in C. The b ratio bound is pointwise at every possible true terminal phase. Its physical failure measure has total mass <=1 on the strip. This remains valid if it is singular in physical time, since the estimates on the other factors hold at that time. All actual jumps, continuous receivers and overshoots are included.

At least n indices other than b are good in both patterns. At least n-|B|-|B'| of them also have core noise on both sides. A core/core good factor is at most C exp[-A min(r,1-r)z] for any predeclared A once z is sufficiently fine, by splitting the decoder and applying Hölder. Every other factor in (3) is <=1. If |B|+|B'|<n there is therefore at least one clean factor. Its arbitrarily large fine exponent pays the largest cost in the bracket, bounded by C^k exp(r M z), and the single terminal cost exp(r C_0 z).

In the complementary case m=|B|, m'=|B'| satisfy m+m'>=n>=4. Let f(0)=0, f(1)=M/2, f(m)=M for m>=2. Apart from Z^(-1)<=1 the bracket in (3) equals

    exp[-z {f(m)+r f(m')-r f(|Bplus|)}].

If m>=2 its exponent coefficient is at least (1-r)M. If m=0, then m'>=4 and |Bplus|=1, giving rM/2. If m=1, then m'>=3 and the coefficient is at least M/2, whether or not b was already in B. In particular every case has coefficient at least

    delta_r M,      delta_r=min(1-r,r/2,1/2)>0.                        (4)

There is no factor k r or k(1-r) required to exceed one. The two different positive penalties at one and at two or more broad slots produce (4).

For any prescribed L_*>0 first choose M so that delta_r M-r C_0>L_* with slack, then choose the clean-factor rate A to cover r(M+C_0)+L_* with slack at the factor min(r,1-r). There are finitely many blocks and pairs of status and broad patterns for each fixed k. On increasing the starting fine scale, (3) summed over this complete original receipt is at most exp(-L_* z). The same choices can be made for any predeclared finite set of r values. In particular one may use both theta and 1-theta in the full affine Rényi derivative of P_0^(1-theta)P_1^theta, or both p and 1-p in the full Euler derivative of (P_0+P_1)(u_0u_1)^p. Half powers bound the Brier and Shannon gradients. The exponential rate is arbitrary also when k theta is restricted in advance to be very small. Constants and the starting scale depend on the chosen powers, k and L_*.

For the honest fine face, every tuple with |B|<=1 can be misclassified by the strict-majority decoder only if l-1 or more of its t_* selected good coordinates have bad core noise (one exceptional broad coordinate can be ignored). Here n>=4 guarantees l-1>=1. The chance of |B|>=2 is at most 2^k exp(-Mz). The integrated Bayes mistake mass is therefore at most C_(k,A)exp[-A(l-1)z]+2^k exp(-Mz). The usual Bayes, Shannon and fractional-power inequalities, or the two-region Hölder inequality for the asymmetric Rényi affinity, give any predeclared fine exponent by choosing A,M with the appropriate margins.

## 3. The cost of moving the pattern probabilities

Only the mixing weights in (1) are differentiated in this paragraph. At fixed z let lambda_B=f(|B|). Then

    d pi_B/dz = pi_B [sum_C pi_C lambda_C - lambda_B],
    |d pi_B/dz|<=2M pi_B.                                              (5)

Differentiate (2) in these weights while holding its core, stop, other-z terms and physical phase fixed. For any term receiving its original status pattern S and broad pattern B, choose an arbitrary distinguished slot b. In the denominator require that slot good (always admissible) and replace B by Bplus. Its other k-1 status factors are unchanged. There are again at least n jointly good slots there. The distinguished original slot now carries its actual ordinary finite submeasure instead of a one-block receipt and has mass at most one. Thus (3)-(4) apply verbatim after multiplication by 2M. The absolute moving-weight contribution to each of the above integrated functionals is itself arbitrarily exponentially small at sufficiently fine scales. At a positive floor the global odds are finite by the all-broad, all-good denominator term, the bound (1) for the normalized weights and the positive status masses. Chain rule follows using this bound, the finite mixtures and integrability of their component densities locally in z. Every frozen pattern, including the common choice B, is an independent free-chart translation subject to the moment requirement of the physical calculation. The signed term (5) must still be included when the weights change.

The exponential trace statement is per fixed h for the entire positive physical-time receipt. It is not a pointwise density bound in physical time. Lebesgue horizon averaging, or separate trace arguments, are needed for weights on a graph. Bounds in the interval preceding the onset of clean-core separation are not implied by (3)-(4). In particular the cost of admission from a coarse experiment remains open.

Sources: OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, audit d5190ba9f2d942112d2587b01f9521da192aff58; GTR29 v1 ea80aaf701aa8819c1ae91c52b792d6c55d5f1bc, audit 8564a43e719df0e3eb2577da812b218ba77edaaf. The correlated broad choices and the three-case estimate above are new.
