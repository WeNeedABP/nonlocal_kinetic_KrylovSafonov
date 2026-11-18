# Entropy-weighted mark residuals without a reciprocal density-power loss

Date: 2026-11-18 UTC. Author: /root.
Identifier: **EWR28**, version 2.
Version 2 makes the fixed-floor legality of the full source pairing explicit;
the estimates and parameter choices are unchanged. Exact version 1 is preserved.
Status: written same-law weighted approximation theorem; independent audit requested.
The finite-factor binary physical current remains unproved. This note does
not assert a solution of the original target.

RQP28 identified a feedback in an ABSOLUTE L1 source certificate divided by
the density exponent. The actual CSP28 gradient has more structure: it is
bounded by a color log-likelihood ratio. Entropy duality controls that ratio
against the derivative kernels needed by JOP. In addition, a true large-mark
residual above the baseline has nonnegative receiving terms. Together these
facts remove the reciprocal-exponent loss from this particular source
interface, in every dimension and for every 0<sigma<2.

## 1. Same actual colors, declared density bound and test

Let mu_0,mu_1 be the two original-color submeasures of one actual latent
population, with masses m_i and total mass m<=1. Latent history is allowed;
Z denotes its physical phase coordinate. The actual increment multiplier
obeys lambda<=q(zeta,w)=q(zeta,-w)<=Lambda.

Use FRA/PEA's two-oblique stable probability density K_h, h0<=h<=1,
with the unchanged second family b2=1, a2=lambda/4. The first family has
0<b1<=1/2 and a1=lambda b1/4. Put

    P_i(y)=int K_h(y-Z) mu_i(dzeta),  P=P0+P1,
    kappa_h=h^(-1/sigma),  Z0=1+log(1/h0).

The letter Z0 denotes log width, not the physical coordinate Z. Constants
below are structural and uniform in b1. The same proof works for a Gaussian
kernel with the corresponding directional scale.

Fix one number M_den>=1 bounding P over the ENTIRE declared physical-time
and h family. Let 0<delta<=1/2, r=1+delta, and assume

    delta log M_den <= C0.                              (EWR1)

Use CSP28's fixed-cone monotone repair

    c_delta=(1-2^(-delta))/delta,
    a=c_delta(r M_den^delta-1),
    Htilde(P0,P1)
      =[2^(-delta)P^r-P0^r-P1^r]/delta+(c_delta+a)P,
    beta_i=partial_i Htilde,
    E=int Htilde(P0,P1)dy.

It is essential that M_den, delta and a are fixed during differentiation.
CSP's exact identities give, on this cone,

    0<=beta_i<=C_[C0] [1+log(P/P_i)],
    0<=sum_i beta_i P_i<=Htilde<=(c_delta+a)P<=C_[C0]P. (EWR2)

To prove the first bound, use
(P^delta-P_i^delta)/delta<=P^delta log(P/P_i) in CSP11 and drop only
the negative term (2^(-delta)-1)P^delta. The other bounds are CSP16--18.
If m_i=0 its channel is omitted. Otherwise K_h>0 makes P_i>0 everywhere.

## 2. An entropy-weighted derivative-kernel lemma

For k=0,1,2, for any unit mark directions e_1,...,e_k, and any mark w,

    sum_i int mu_i(dzeta) int beta_i(y)
       |D_(L e1)...D_(L ek) K_h(y-Z-Lw)|dy
       <= C kappa_h^k [1+kappa_h^2 |w|^2].             (EWR3)

Here L=D0 is the physical velocity injection in the physical chart. The
same bound holds for D_j(h), or any declared direction map whose image
under the kinetic dilation has norm at most C kappa_h. The constants in
EWR3 may depend on C0 but not on delta, the fine floor, the original
population, its phase support, or any original color mass.

### Proof, including the stable Gaussian mixture

Scale by S_h=diag(h^(1+1/sigma)Id,h^(1/sigma)Id). FRA's kernel is the
law of a centered Gaussian with random covariance C=C2+C1 in these
unit coordinates. The second family's covariance C2 alone is positive
definite and has every inverse-norm moment finite, by the separated
stable-clock argument in FRA6.1a. Thus

    E ||C^(-1)||^j <= C_j for every finite j,           (EWR4)

uniformly in b1, since C>=C2. No positive covariance moment is needed
for this derivative argument.

For a Gaussian derivative of order k<=2 in unit-bounded directions,
its absolute value divided by that Gaussian density is at most

    W_k(C,G)=C_k [1+||C^(-1)||^(k/2)](1+|G|^k),

where G is a standard Gaussian vector. Enlarge C_k so W_k>=1.
The derivative scaling contributes kappa_h^k. The weight is even in G,
and EWR4 gives uniform bounds for E W_k, E W_k log W_k, and
E[W_k ||C^(-1)||]. All are finite; k is fixed here.

Fix a color with m_i>0 and let B_i be the joint probability measure of
its normalized latent source, the covariance C, and the unshifted Gaussian
output Y=Z+S_h C^(1/2)G. Its output density is P_i/m_i. For
ell_i(Y)=log(P/P_i)>=0,

    int exp(ell_i) dB_i = m/m_i.                      (EWR5)

Consider the joint measure obtained by shifting the Gaussian output by
Lw and weighting it by W_k. Divide it by A_k=E W_k to make a probability
Q_i. Its entropy relative to B_i is bounded by

    D_KL(Q_i || B_i) <= C[1+|S_h^(-1)Lw|^2]
                          <=C[1+kappa_h^2 |w|^2].    (EWR6)

Indeed the logarithm of the Gaussian shift likelihood is a linear term
in G plus one half of the squared shift in C^(-1). The W_k-weighted
linear term has expectation zero by evenness. The remaining entropy
terms are E(W_k log W_k), log A_k and the inverse covariance moment
already bounded above. The original latent coordinate cancels from
this likelihood ratio, so no phase density or moment is assumed.

The elementary entropy variational inequality and EWR5 now imply

    int ell_i dQ_i
      <=D_KL(Q_i||B_i)+log(m/m_i).

After multiplication by m_i A_k kappa_h^k, this controls the integral
of ell_i against the absolute derivative kernel by

    C m_i kappa_h^k [1+kappa_h^2 |w|^2+log(m/m_i)].    (EWR7)

Use EWR2 and sum over i. The color term satisfies
sum_i m_i log(m/m_i)<=m log2. This proves EWR3. The same argument
with a deterministic covariance proves the Gaussian case directly.

All probability-space calculations can first be done with strictly positive
color masses and then passed to zero masses by the displayed bound. The
weighted derivative measure only DOMINATES the absolute derivative; no
claim that an absolute derivative itself is a probability is made.

## 3. One fixed mark dictionary, with only its features masked by h

Choose a mark cutoff parameter B>=2, a Jackson frequency N>=2, and
0<tau<=1/8. Here B is a mark-radius multiplier, not a posterior label.
Set kappa_max=h0^(-1/sigma) and

    r_min=tau^(1/(2-sigma))/kappa_max.

Make one fixed family of dyadic radial shells from r_min to 4B, with
a possible shortened last shell. On each shell use exactly JOP28's
positive, reversible, even, finite-rank Jackson operator S_(j,N), applied
to the original q at each latent sender. Its values remain in
[lambda,Lambda]. The number J of shells obeys

    J<=C[Z0+log B+log(1/tau)].                       (EWR8)

At a given h, activate the WHOLE shells whose lower radius a_j obeys
kappa_h a_j<=B. Set

    qhat_h(zeta,w)=S_(j,N) q(zeta,.)(w) on active shells,
                  lambda on every other mark.        (EWR9)

The active union ends between B/kappa_h and 2B/kappa_h (up to a
structural endpoint factor); it is nonempty with the displayed choices.
Thus all inactive marks outside the small core have magnitude at least
c B/kappa_h. Boundary spheres are null and assigned once.

There is one FIXED latent vector b(t,zeta) containing the constant lambda
and every shell's Jackson coefficients. It is independent of h. The mark
feature vector c_h(w) activates only the matching whole shell, or its
baseline coordinate on the complement. JOP's exact factor bounds give

    qhat_h=<b,c_h>,
    ||b||<=Lambda sqrt(J+1),
    ||c_h(w)||<=C N^(d/2),
    R_H^2<=C Lambda^2(J+1)N^d.                       (EWR10)

The distinction matters: h-dependent c_h is harmless in the FROZEN-h
physical factor inequality, while the auxiliary posterior potential is
built from P_h(b mu), with the SAME fixed b over the whole h interval.
Its h derivative never differentiates c_h. No moving latent-label term
has been deleted. The physical law is always q; qhat_h is only the
factor term in an exact observed equation with its literal residual.
No new law having the h-dependent multiplier is asserted to exist.

## 4. Complete lower bound for the actual entropy source

Write the exact residual of the frozen-h observed physical generator as

    e_i(y)=int mu_i(dzeta) int [q-qhat_h](zeta,w)
                         J_w K_h(y-Z) nu(dw),
    J_w K=[K(.+Lw)+K(.-Lw)-2K]/2.

This is a paired-PV expression with the original full stable measure.
For the ACTUAL beta_i at this same population and h,

    sum_i int beta_i e_i dy
      >=-C kappa_h^sigma [tau+N^(-2) B^(4-sigma)]
                         -C kappa_h^sigma B^(-sigma) E. (EWR11)

Every receiving tail is included. At fixed delta>0 and h0>0, CSP12
still gives a finite global bound C_(delta,M_den) for beta_i. The full
observed source is L1 by the paired derivative and stable-tail bounds,
so the actual beta-source pairing is absolutely finite. This crude bound
is used only for legality, not in the uniform EWR11 estimate. In particular
one does not integrate the quadratic-in-w right side of EWR3 over the
whole stable tail. The proof treats the three actual pieces as follows.

### Small core

On |w|<r_min, use the second-order paired Taylor formula. EWR3 for k=2
at shifts of size at most |w|, together with kappa_h r_min<=1, gives

    sum_i int mu_i int beta_i |J_w K_h|dy
                                  <=C kappa_h^2 |w|^2.

Thus its absolute residual is at most
C kappa_h^2 r_min^(2-sigma)<=C tau kappa_h^sigma.
No separately divergent first-difference integral is introduced.

### Active shells

Self-adjointness of S_(j,N) gives JOP's exact mark cancellation for
each sender before averaging. Hold beta_i fixed. Its weighted derivative
bounds follow from EWR3. In particular the first mark derivative of the
paired kernel vanishes at zero; integrating its second derivative along
the mark segment gives a weighted bound

    C kappa_h^2 |w|[1+kappa_h^2 |w|^2]

for the first derivative. After the radial coordinate change and the
great-circle angular differentiation used in JOP, the second-derivative
and reflecting-endpoint variation bounds on shell j are therefore

    C (kappa_h a_j)^2 [1+(kappa_h a_j)^2].

These are bounds AFTER integrating the absolute value against the actual
colored latent measures and beta_i. That order is legitimate by Tonelli;
no sourcewise likelihood-ratio bound is assumed.

JOP's even Jackson kernel has second moment at most C N^(-2). Its
integrated radial Taylor formula includes the two reflected derivative
jumps; the angular operator has the same bound. Consequently the absolute
active-shell residual is bounded by

    C N^(-2) sum_active a_j^(-sigma)
                    [(kappa_h a_j)^2+(kappa_h a_j)^4]
        <=C kappa_h^sigma N^(-2) B^(4-sigma).         (EWR12)

The last geometric sum uses 0<sigma<2 and kappa_h a_j<=B. Arbitrary
roughness of q is irrelevant: the smooth kernel, not q, is differentiated.

### True large tail

On the inactive large marks qhat_h=lambda, so q-qhat_h>=0. Because
beta_i>=0, BOTH actual receiving terms in this residual are nonnegative.
Its only lower debit is the sender loss. Keeping that loss and using
the exact nonhomogeneous Euler inequality in EWR2 gives

    sum_i int beta_i e_i^tail
      >=-Lambda nu(|w|>=c B/kappa_h) sum_i int beta_i P_i
      >=-C kappa_h^sigma B^(-sigma) E.              (EWR13)

This is a one-sided estimate of the true residual, not an absolute
approximation of the tail and not removal of its receivers. Summing the
three pieces proves EWR11. All constants are independent of delta under
EWR1, so the reciprocal-power loss in RQP's crude certificate is absent.

## 5. A polynomial-rank parameter choice that pays the whole source

Let the actual physical-time interval have fixed length T, with finite
total color mass bounded by one throughout. Integrate EWR11 over that
time and over h0<=h<=1. Since E<=C and
int_(h0)^1 kappa_h^sigma dh=log(1/h0), the TOTAL adverse residual is

    <=C_T Z0 [tau+N^(-2)B^(4-sigma)+B^(-sigma)].     (EWR14)

It tends to zero with the explicit choice

    B=Z0^b,             b>1/sigma,
    N=ceil(Z0^a0),      2a0>1+b(4-sigma),
    tau=Z0^(-s0),       s0>1.                       (EWR15)

For bounded small Z0 one can enlarge these parameters to meet B,N>=2
and tau<=1/8; only the limit matters. The fixed factor dictionary has

    R_H^2<=C Z0^(1+a0 d).                           (EWR16)

Use RQP's safe PEA exponent

    delta=c Z0^[-(1+a0 d)(1+1/sigma)].              (EWR17)

Then delta Z0 tends to zero. FRA's density bound M_den<=C exp(Q Z0)
makes EWR1 valid, and the monotone CSP correction tends to zero at the
faces whenever CSP's stated negative-entropy/moment premise holds.
Thus the source payment and exponent calibration are compatible for
EVERY d>=1 and 0<sigma<2. There is no exceptional dimensional range
in EWR14--17.

This improves an interface, not the remaining physical current. In
particular EWR14 cannot replace or cancel a finite-factor coefficient
potential by itself, nor does it compare an unweighted auxiliary boundary
to a normalized binary boundary without its actual constants.

## 6. Exact remaining obligation and provenance

The next mathematical task is a full finite-factor signed binary current
for CSP's concave test, with its auxiliary coefficient-potential terms
and all coarse/fine/time faces. Unpolarized PEA inequalities still cannot
be subtracted to obtain it. The actual process, original colors, full
receivers and h-fixed latent dictionary must remain those above.

Sources read at the load-bearing statements:

- CSP28 v2, `63c7990674ab58bf8a66cecf64aeb09c3c618a56`:
  exact concavity, fixed-floor monotone repair and Euler defect.
- RQP28 v1, `62246ec1d8e1772094cf98426f5eef508fa34f3b`:
  stable smoothing scales, safe PEA exponent and the previous crude
  precision/exponent certificate.
- JOP28 v1, `b3c4e22e051f5b4007fa0949dd7400471ae1ae3b`:
  positive reversible shell projection, endpoint variation and factorization.
- FRA, `2f510031b18ab0f23d485fe1b806a6c45185c454`, Sections 3 and 6:
  exact oblique commutator and stable-clock Gaussian subordination.
- PEA, `6b070a27abe74cc07f319026ce1036ddfd7f0b54`, Sections 2--6:
  fixed latent vector in the auxiliary potential, physical factor use-point.

The entropy-weighted derivative lemma and EWR11--17 are derived here.
Fixed research deadline: 2026-11-18 04:39:15 UTC.

Version provenance: exact version 1 is retained in
`versions/root_entropy_weighted_mark_residual_without_inverse_power_v1.md`,
blob `03fe3e52fef89881215b191b9a3d433ff8e573dd`.
