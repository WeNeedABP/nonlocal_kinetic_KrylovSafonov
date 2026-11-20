# Independent audit of the quadratic finite common action

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/duality_quadratic_finite_common_action_and_heat_gain.md`,
exact Git blob **3cd104fadbbe9df03e9075dbdc5bfafec5161b74**.
The complete candidate was read. The exact common-channel Hölder
argument in FCH34 and the capped scalar comparison in CTA/FCI were
read and independently checked previously in this window. The
quadratic formulas below were reconstructed independently, not
inferred by changing the name of the Hellinger entropy.

Verdict: **NO_GAP_FOUND in the stated common-channel, finite-cap scope**.

## Convex height action and genuine finite jump

The variational formula for M has optimal s0=n1/(n0+n1), s1=n0/(n0+n1).
Its height/classifier integrand u^-p s^2 has determinant
2p(1-p)s^2 u^-2p-2 and nonnegative diagonal entries. Joint convexity,
followed by partial minimization on the affine classifier constraint,
proves convexity of J_K for 0<p<=1. This is the stated prior PH case.

After pulling the actual post output back by the common increment,
Hölder gives Q8 with the original receiving mean m_i(z). The output
classifier norms are in L^(2eta), where 2eta>=1, so Minkowski gives
t0+t1>=1. Normalizing them and applying the pre-observation variational
formula proves Epost>=J_K(m). Thus B_G+C_G is the exact finite
source-subtracted action; it is neither a population tangent nor a
second independent reserve.

## Tempering and full heat comparison

Direct minimization of v^-p S+pTv gives the coefficient p+1 and
powers T^(1-eta)S^eta in Q14. The pre-output identity n_i s_i=e
then gives c_i=e s_i^-r, with r=2eta-1, and the variational power
1+r gives exactly M_r(c)=e. Pushing the SAME common channel to c_i
proves Q13. All test directions and source signs agree with Q4.

At a fixed receiving output, e-weighting the actual translated
pre-output law yields the literal probability nu_y. The affine
terms in phi_(1+r) cancel because both classifiers sum to one; this
proves Q18 including its normalization by E=G_*e. The untempered
formula at r=1 is the same probability experiment, since n_i=e/s_i.

The true common height cap gives s_i>=beta=(1+U^p)^-1, so every
admissible t_i/s_i lies in [0,beta^-1]. On this entire interval,
phi''_(1+r)>=r(1+r)beta^(1-r). Taylor's integral formula about one
is valid also at zero by continuity and gives Q19. Taking the
infimum preserves the lower bound. The final coefficient is
(p+1)r(1+r)/2=r, proving exactly chi=r beta^(1-r). There is no
unstated output-density comparison or artificial colour floor.
The reserve degenerates at p=1 as explicitly stated.

The logarithmic estimate in Q20 follows from
log(1+U^p)<=log 2+p log U; hence p->0 and p^2 log U->0 imply chi->1
even while U^-p->0 on the native diagonal. This is compatible with
QFF, but does not transfer an unproved residual-row action.

## Gaussian and original-clock consequence

For heat parameter l equal to ACTUAL covariance, differentiating
the quadratic perspective under (1/2)Delta_D gives exactly
integral a_l |D^T grad pi_l|^2, with coefficient one. Tonelli then
integrates Q from l/c_- to infinity and gives
c_a c_-^a/a times l^-a. This verifies Q22 and all covariance factors.
The physical common-branch rate multiplies the reserve once.

Finite classical cap, positive observation age and the usual even
compensated finite-band passage justify the stated original signed
means. The positive gains pass monotonically. The theorem does not
require a Gaussian observer, a phase density of the incoming law,
or a state-independent residual kernel. Conversely it supplies no
sign for that residual kernel and no complete fine/coarse/source
rectangle. Those restrictions are correctly retained in Q6.
