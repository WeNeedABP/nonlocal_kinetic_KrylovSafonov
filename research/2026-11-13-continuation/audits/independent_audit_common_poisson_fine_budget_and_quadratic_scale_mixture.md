# Independent audit of the common Poisson moving fine budget and quadratic scale mixture

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Sources audited:

- **MCS v1**, 97c7fe17997ca77370752b28ca7d6184cc2b39a2,
  notes/common_poisson_marking_and_moving_critical_source_fine_budget.md.
- **QSM v1**, 50a030406fc80379be6cd7842c950f0928539442,
  notes/actual_scale_mixture_quadratic_prior_posterior_comparison.md.

Verdict: **NO_GAP_FOUND in the stated moving-prior fine-face and
statistical-comparison scope.** Neither source proves a current bound.
The exact original target remains unresolved.

## 1. The common marking represents actual physical jumps

I read SAC 8cb7aba2f85ab5f2476d59afb802e22eeabde1df, PCB
baf9ee27beb960309a751597b31b319747d9d51a, and LCT
78fe9efaf48416da618348d26535321e1beffd5a in addition to the two
audited sources. MCS's retained scale channel is SAC's constant
natural additive branch, not its whole even completion.

The Peetre comparison for the fixed Student natural row gives the
stated deterministic lower density k0(w). A small reserved part can
be marked without changing the physical generator. On finite mark
annuli the resulting simple marked point process has a deterministic
nonatomic compensator. Its exponential martingale for deterministic
nonnegative mark tests gives the Poisson Laplace functional and
conditional independent increments. Increasing the annuli constructs
the stated Poisson random measure. The same conditional calculation
after the bounded first source S follows by stopping-time approximation
(or by the corresponding predictable shifted exponential tests).
It does not require independence of the physical trajectory from
those marks.

For a fixed z, the probability of retaining a physical jump is exactly
kappa_z Gamma_(l_z) divided by the full physical jump density, whichever
intermediate core thinning is used. Thus its marginal marked-law
distribution is exactly the SAC retained branch. When LCT needs the
whole original-even channel, the companion branch may be assigned
separately for this fixed z; the reservation guarantees that it fits.
One does not need all the even completions to be disjoint simultaneously.
This verifies the same-law use of the uniform LCT estimate.

## 2. Thinning localization and both Poisson cumulants

Put m=d+sigma and a=m/sigma. The ratio defining p_z is a fixed constant
times

(|w|/l_z)^m <w/l_z>^(-2m) <w>^m.

For |w|<=1, with b=-sigma log|w|, it is bounded by
C exp[-a|z-b|]. For |w|>=1 it is bounded by C exp(-az).
Reducing the fixed source prefactor makes the upper constant at
most one. This proves MCS7 globally, including the receiving tail.

For 0<epsilon<d/m, one has a(1-epsilon)>1. In small radial marks,
k0(w)dw is bounded by C r^(-1-sigma)dr. The change b=-sigma log r
therefore bounds the fractional thinning moment by

C int_0^infinity exp(b) exp[-a(1-epsilon)|z-b|] db
<=C exp(z).

The full large-mark part is finite and smaller. This independently
reconstructs MCS8 and its precise exponent restriction.

For the integrated scale weight, the marks retained at a fixed
(w,u) occupy a z interval of length at most
2a^{-1} log(P/u). Hence W_Z<=C log(1/u), independently of c and Z.
Choose theta so theta C<=epsilon. Then

exp(theta W_Z)-1<=theta W_Z u^(-epsilon).

Interchanging its nonnegative integrals gives the factors
p_z^(1-epsilon)/(1-epsilon) from u and exp(-z) from the actual
exponential physical age. These cancel the exp(z) bound above.
The exact Poisson exponential formula thus yields
log E exp(theta A_Z)<=C0 theta Z, with the seed included.

The same argument applies to the second cumulant because
W_Z^2<=C_epsilon W_Z u^(-epsilon). It gives Var A_Z<=CZ.
For each fixed z, direct Poisson calculation gives

E L_z=exp(-c/h_z)+(1-exp(-c/h_z))=1,
Var L_z=(1-exp(-2c/h_z))/(2 kappa_z h_z).

These are conditional on the first-source data. Overlap of the
different scale markings is fully retained in W_Z; they have not
been treated as independent channels.

## 3. Random threshold legality and the MCS fine face

Chernoff at integers and a union bound yield
P(sup_n(A_n-Kn)>r)<=C exp(-theta r) when K>C0+2/theta.
The explicit R_c in MCS5 then gives A_Z(c)<=KZ+R_c for every
real Z>=0, on one event of probability one for that c.
The Poisson integral supplies a jointly measurable version in c,
and the countable supremum preserves that property. Its uniform
exponential tail gives all the time-integrated moments used later.

In particular evaluation at D(c)/(b0 alpha) is pathwise legal,
even though D(c), counts, velocity, and the hidden bit are correlated.
After the exact variable change c=L-exp(-z), positivity permits
extension to one common physical strip. Layer cake is therefore
bounded by

C alpha^{-1} E int D(c)dc + E int R_c dc.

This is the new common-prior argument; applying a separate recent
fidelity estimate for each z would not justify it.

For displacement, the fixed-scale second moment of L_z and an
ordinary natural velocity 2beta moment imply
E[L_z |V|^beta]<=C by Cauchy--Schwarz. The independent genuine copy
has the stated small-time beta moment for beta<sigma. The full
displacement is consequently bounded by C tau^beta. Against the
level separation exp(-z/4), Markov gives the summable
exp(-3beta z/4). This confirms the immutable MCS fine budget.

The original birth S remains observed here, so the common spatial
decoder is evaluated at the correct physical time S+c. The current
audit does not silently substitute the separate hidden-birth
absolute-time formulation.

## 4. Quadratic law and posterior comparisons in QSM

Because E[A_Z|first-source data]=Z, rho_Z=A_Z/Z has mean one and
preserves those initial/source and color masses. It is a density at
the one observation age c, not a density martingale in c. The stated
variance bound gives chi-squared divergence <=C/Z on the actual
marked prefix law. Projection and an independent common observation
kernel preserve or contract it.

The inequalities for total variation and Hellinger follow directly
from Cauchy--Schwarz and (sqrt(rho)-1)^2<=(rho-1)^2. The entropy bound is

E[rho log rho]<=E[rho(rho-1)]=E[(rho-1)^2].

For finite source populations these probability statements are applied
after the same fixed positive normalization; returning to homogeneous
risk only multiplies by the unchanged mass.

I independently checked the two-prior posterior lemma. With conditional
Hellinger square h_y^2 and output masses p,q, bounded G gives
|u_P-u_Q|^2<=h_y^2. The full Hellinger square disintegrates as

int (sqrt p-sqrt q)^2 + int sqrt(pq) h_y^2.

The inequality
p<=2sqrt(pq)+2(sqrt p-sqrt q)^2, and its q analogue, together with
h_y^2<=2, bounds BOTH posterior squared errors by one universal
multiple of the full distance. Where one output law vanishes,
the first square already pays the other law's output mass.
Thus QSM5 and QSM6 need no bounded density ratio or reverse
chi-squared estimate.

The conclusion compares the scale mixture to the ORDINARY actual
population. It does not compare either one to product birth.
Revealing the inner scale would give the different density L_z
on the joint scale/path space and would forfeit this C/Z conclusion.

## 5. QSM's second moving fine budget and same-field passage

The envelope gives rho_Z<=K+R_c/Z. Consequently the scale integral
below the correlated threshold T_c=D(c)/(b0 alpha) is bounded by
K T_c+R_c log(1+T_c). On the joint physical-time/probability measure,

E int R_c log(1+T_c)dc
<= (E int R_c^2 dc)^(1/2)
   (E int log^2(1+T_c)dc)^(1/2)
<= C (alpha^{-1} E int D(c)dc)^(1/2).

The last inequality uses log^2(1+t)<=Ct. This proves the claimed
uniform bad-level budget without any independence at the threshold.
The uniform second moment of rho_Z supplies the same displacement
estimate as above. Revealing the inner scale decreases Bayes risk,
so its separate fine-face statement has the stated direction.

For F or U, LCT supplies the pointwise aggregate same-field
calibration uniformly when kappa_z h_z=c_*. Averaging in z preserves
it for rho_Z. Comparing clipped squared losses of the SAME field
and I bounds their true conditional-variance difference by
2 E|G-I|. Thus the integrated difference is C d_j Zmax.
It is bounded at Zmax of order 1/alpha and vanishes only under
alpha Zmax->0 after removing the fixed-alpha approximation errors,
exactly as the sources state.

The actual scale, age, normalization, and birth/death derivatives
remain outside these static and fine-face estimates. In particular,
C/Z posterior squared error alone does not prove a C/(tau Z)
physical current bound or permit discarding the full receiving
square. No such inference is made in this audit.
