# Independent audit of PCM30's power-law mixture

Date: 2026-11-18 UTC. Auditor: /root/forecast_energy.
Identifier: **FE-PCM30-A1**.
Frozen source: PCM30 v1, blob
9bbea091aa535bb5df6aa661aa952f50c62ba3b1.

Verdict: **NO_GAP_FOUND in the stated auxiliary conclusions.**
The cutoff-uniform static estimate, actual localized clock gain and
outer-one exact current are supported. The signed dilation comparison
remains open exactly as declared in the source.

## 1. Fractional-clock bound

For v=qK/s>0, the positive mixture has pointwise fraction at most

    int_1^infinity min(1,v zeta) chi zeta^(-1-chi)dzeta.

Splitting at zeta=1/v gives
(v^chi-chi v)/(1-chi) for 0<v<1 and one for v>=1.
Thus PCM10--11 have the correct normalization and no cutoff dependence.
The statement at s<=0 is interpreted as zero and creates no division
by zero.

The total mixing mass 1-N^(-chi) is at most one. Hence the particle
loss lies between the base and twice the base. Its decision gradient
lies between u and 2u. This latter comparison is independent of N
and holds for every interpolating mixing weight theta.

## 2. KKT at the true augmented optimizer

The constrained optimizer belongs to the one augmented objective,
not to the base objective. Its v-gradient masses satisfy the correct
interior equality and endpoint inequalities. Since
v0v1<=4Theta0Theta1 and the outward derivative is at most 2sqrt(Theta),
the proof of FLG's risk-sensitive estimate transfers with fixed constants.

The bound V_i<=4 P_i^(1/q)B_theta^(1-1/q) uses the BASE particle cost
evaluated at the AUGMENTED optimizer. That cost is bounded above by
the augmented cost there. It does not use a false ordering between
gradients at two different decisions.

All Holder exponents are the same as in audited FLG30 v2. The risk
power is positive for fixed m>2/p and sufficiently large q. The
remaining reference-density factor is integrable because rho is
normalized. No negative padding power is inserted in PCM17.

## 3. Only the first clock moment is needed

For chi<=1/(2m),

    E K^(2 chi m)<=(E K)^(2 chi m)

by concavity. Cauchy therefore bounds the first factor of PCM19 by
C alpha^(chi m). The other factor is a finite raw-tail moment of
order 4(q-1)+O_m(1), not an exponential moment. The native schedule
makes that order times alpha/delta small and keeps its true-box
power below beta. Thus the displayed Cauchy estimate is valid
uniformly in N.

Applying the actual theta-envelope derivative to the pointwise
mixture bound then gives
partial_theta E<=C D^(-chi) E_theta^nu. The comparison
E_base<=E_theta<=2^p E_base, including the SAME padding, is correct.
Integrating proves PCM21.

The fine-face payment correctly fixes a strictly positive lower
risk exponent before choosing its constant B_*. It uses the
exponential fine risk, not only the algebraic D^(-chi) factor.

## 4. Clock coefficient and the cutoff endpoint

Differentiating each integrand in the genuine native direction
ds=dk=dK gives

    (q/delta)[u+(zeta-1)u_zeta].

Adding the base and integrating the mixing measure yields PCM23.
On 2<=zeta<=min(N,s/(2qK)), the bound
(s-zeta K)^(q-1)>=s^(q-1)/2 and zeta-1>=zeta/2 proves PCM24,
including its coefficient chi/[4(1-chi)].

At K=0, u_zeta=u. The total coefficient simplifies exactly to

    (q/delta)u[1+int_1^N zeta pi(dzeta)]
     =(q/delta)u[1+chi(N^(1-chi)-1)/(1-chi)].

This is PCM25. No infinite-cutoff derivative is used.
The conditional D^(1-chi) interpretation is explicitly restricted
to s>=delta/4 and K<=C alpha. The source correctly does not promote
an unweighted probability estimate to a dK-weighted assertion.

## 5. True receiving current and scope

K is continuous at every actual mark, so the positive q-1 hinge
mixture has the same integration interval at sender and receiver.
The exact conjugate identity can be integrated first in its internal
hinge shift, then in zeta. The resulting full-mark remainder is
nonnegative and the signed inverse-kernel term has exactly q-2,
as stated in PCM28--30.

The same physical future-free chart fixes the negative dilation
sign as in audited SAC30. The current is explicitly for outer
power one. PCM does not infer an outer-p dynamic identity from its
static outer-p estimate.

Particle growth and source slope cost at most a factor two,
uniformly in N. Middle receivers vanish literally for every
decision; opposite endpoint extensions are paid on the actual
rare receiving event; true box growth remains q alpha.
No new K or N power is inserted in those tail values.

## 6. Remaining limitation

The audited note supplies a legitimate strengthened one-envelope
tool. It does not prove

    weighted [native clock gain + full receiving reserve - dilation]
       >=-o(1).

Its gain is localized by the actual accumulated K and the actual
hinge size s. Its static small excess does not bound an unsigned
age integral or a derivative. These are retained mathematical
obligations, not omissions repaired by this audit.

Supporting exact sources used for the audit: PCM30 v1 above;
SAC30 v1 a6c7255273ce317e5358d7fc85952b039c59ecef and
FE-SAC30-A1 a8a86cc8a1f951e1a0dda614fa8744d337a26075;
FLG30 v2 9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a;
CPB v2 9c264371414cff9e6206dfe9c9abb6c36147c00d;
WFC30 v1 609928baa2f39b5307d6e4d15a1f5f7ae8c82a90.
