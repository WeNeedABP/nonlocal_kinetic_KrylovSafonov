# Independent audit of the frozen all-mark current experiment

Date: 2026-11-10 UTC. Reviewer: /root/transport_alternative.
Verdict: **NO_GAP_FOUND in the stated auxiliary statistical scope.**
This verdict does not establish a derivative along the kinetic physical/copy characteristic.

## Frozen object and sources read

Reviewed source:
- notes/frozen_all_mark_experiment_and_initial_positive_current.md
- Exact Git blob: 7c211fe701e4b003838b52b2dd9523045e84c94d (FPI).

Supporting sources read completely for this audit:
- CSM, bfd13423a1af65528770783aa64daa8212e48007.
- SCE, 30d4bf1ccdd13ad233d9881c22319e839360a485.

The audit was performed from immutable GitHub blob reads after the local
runtime became unavailable. No source file was edited and no numerical
experiment is used.

## 1. General binary Poisson experiment

For fixed 0<u<1, put U=u(1-u), a=(1-u)lambda_0+u lambda_1,
b=lambda_1-lambda_0. Weighted Cauchy gives

\[
(\sqrt{\lambda_1}+\sqrt{\lambda_0})^2
\le a\left({1\over u}+{1\over1-u}\right)={a\over U}.
\]

Multiplication by the squared difference of square roots gives
U b^2/a <= (sqrt(lambda_1)-sqrt(lambda_0))^2 wherever a>0.
Both rates vanish on a=0. Thus S is finite under FPI's H<infinity
hypothesis. This is the direction needed later: U S<=H.

The sigma-finite construction is consistent because its conditional
intensities are deterministic after (I,o) is fixed. Use a common countable
partition into finite-rate bands and independent Poisson restrictions
under each tag. There is no adaptive selection to recompute when a band
is removed. Infinite raw count does not obstruct this construction.

## 2. Matched statistic and full-mark limit

On a finite union K of bands, define S_K=int_K b^2/a and
Z_K=int_(0,h]xK (b/a)(dN-a ds dnu). Its conditional mean is

\[
E[Z_K\mid I=i]=h(i-u)S_K,
\]

since lambda_i-a=(i-u)b. Its conditional variance is
h int_K b^2 lambda_i/a^2; averaging over the two tags gives h S_K.
Consequently

\[
\operatorname{Var}(Z_K)=hS_K+h^2U S_K^2,\qquad
\operatorname{Cov}(I,Z_K)=hU S_K.
\]

The same calculation on the difference of two nested cutoffs proves
L2 convergence as the missing-band S mass tends to zero. In particular
no absolute integrability of b, and no finite total intensity, has been
used. Under either tag the integral can alternatively be centered at its
own Poisson intensity, with finite deterministic mean h(i-u)S.
The conditional variances are separately finite because each is bounded
by the mixture variance divided by the corresponding positive prior
weight.

The L2 limit is measurable with respect to the full observed history.
Orthogonal projection therefore gives

\[
U-Q_h=\operatorname{Var}(E[I\mid{\cal H}_h])
\ge {hU^2S\over1+hUS}.
\]

The degenerate case S=0 is interpreted by continuity and has no gain.

## 3. Affinity and lower risk floor

On a finite band the conditional Poisson affinities equal
exp(-hH_K/2), including zero-rate regions. Independence across bands
gives the product affinity exp(-hH/2); equivalently one may first use
finite-band posterior martingale convergence. With conditional
densities p_0,p_1 under a common dominating probability measure,

\[
{Q_h\over U}
=\int {p_0p_1\over(1-u)p_0+up_1}
\ge\left(\int\sqrt{p_0p_1}\right)^2.
\]

The final inequality is Cauchy with the denominator of total integral
one. Thus Q_h>=U exp(-hH). No mutual absolute continuity of the two
conditional laws is required. This proves the other side of FPI3 and
is compatible with the matched-statistic estimate.

## 4. Frozen selected current

SCE's exact even-pair algebra gives T=G_+-J with J>=0 and
G_+=c^2/a_0. Hence T_+<=G_+<=G_++G_-=G, so p=T_+/G lies in [0,1].
The zero-over-zero accepted term at a_0=0 is taken as zero, as in SCE;
then c=0 and the positive current vanishes. The native coefficient
bound has M_0>0, and M>=2M_0 makes M-a_0 strictly positive.

For the two frozen flag rates,

\[
\lambda_i^+=p\eta_i,\qquad
\lambda_i^-=p(M-\eta_i),
\]

the respective mixture rates are p a_0 and p(M-a_0), and their
contrasts are p(eta_1-eta_0) and its negative. Therefore

\[
U^2S
=pU^2(\eta_1-\eta_0)^2
  \left({1\over a_0}+{1\over M-a_0}\right)
=pG=T_+
\]

mark by mark, with the same zero conventions. Integrating proves
the exact normalization A=U^2S in FPI9. Both signs of an even mark
pair can be integrated against the original even reference measure:
the paired averaging convention is consistent with this normalization.

The square-root denominators are at least a_0 and M-a_0, giving

\[
H\text{ integrand}\le pG/U^2=T_+/U^2
\le M_0|\delta_w^2u|/U.
\]

Separately the integrand is at most 2M. The relative paired-curvature
bound therefore makes the stable Hellinger integral at most
C ell^(-sigma). Combining the general U S<=H inequality with
A=U^2S gives A<=U H, the exact estimate used to bound the denominator
in FPI9. No updated-history score premise is smuggled into this step.

## 5. Integration and scope

For a finite initial population P, the pointwise floor and gain
inequalities integrate directly. Since H(o)<=C/tau and A(o)/U<=H(o),
the common choice h gives

\[
e^{-Ch/\tau}R\le Q_h\le R,\qquad
{h\over1+Ch/\tau}\int A(o)P(do)\le R-Q_h.
\]

This is FPI11, and h=epsilon tau gives FPI12. Absent tags contribute
zero throughout. All rates are those frozen after taking the initial
tag-conditioned coefficient averages. The construction is consequently
different from SCE's repeated observations of a fixed latent Z; it does
not inherit SCE's updated-history score representation.

The premises cover a bounded even coefficient current with the stated
initial copy-score estimate. They do not automatically cover the entire
fast-ground-state transformed row, whose large-jump rate may be unbounded.
Nor does the proof control derivatives of the initial population,
conditional rates, selector, or learning length along physical/copy time.
Replacing R-Q_h by R still leaves a critical R/tau upper clock.
FPI explicitly retains all of these limitations.

The result is a valid new finite-learning comparison for the initial
all-mark positive current. A native signed potential or a same-prior
scale comparison remains to be supplied before it can close the
research target.
