# Joint stable amplitude ordering: an endpoint measure and a sharp spectral threshold

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **JAO**, version 1.
Status: written auxiliary theorem and method obstruction; independent audit requested.
The target and native signed covariance estimate remain unresolved.

This tests a specific next step after MSO: vary the amplitude of its joint
kinetic reference noise to make the additional observation current favorable.
It does not estimate the combined native covariance current. The complete
reference jump measures, rather than only a spatial marginal, are retained.

## 1. The exact reference-noise derivative

Fix d>=1 and 0<sigma<2. Let nu(dw)=|w|^(-d-sigma)dw and
psi(z)=c_(d,sigma)|z|^sigma be its symmetric characteristic exponent.
For tau>0 and a positive C1 amplitude kappa(tau), define a probability
convolution on R^(2d) with exponent

    Phi_tau(xi,eta)=kappa(tau) int_0^tau psi(r xi+eta)dr.       (JAO1)

This is MSO's joint noise (S_tau^x,S_tau^v), with the amplitude varied.
For Schwartz tests, its parameter derivative has the translation-invariant
signed generator A_tau whose Fourier symbol is -partial_tau Phi_tau:

    A_tau = kappa(tau) L_(A_tau^diag)
               + kappa'(tau) int_0^tau L_(A_r^diag) dr,
    A_r^diag w=(r w,w).                                     (JAO2)

Here L_(A_r^diag) f(o)=(1/2)int delta_(A_r^diag w)^2 f(o)nu(dw).
The notation A_tau for the operator is distinct from the explicitly
superscripted diagonal map. Formula JAO2 is an exact differentiation of
JAO1; no physical row or posterior is replaced. On compact positive tau
intervals the quadratic small-mark remainder and stable tail justify the
Schwartz-test calculation.

A negative convolution generator would give a potentially favorable
observation derivative for every Bayes-risk experiment. That stronger
mechanism fails below. Its failure alone does not rule out a signed bound
on the actual native population.

## 2. No finite amplitude derivative reverses the joint Markov generator

**Theorem JAO-A.** At any tau>0 with kappa(tau)>0 and finite kappa'(tau),
-A_tau is not a Markov jump generator, and does not satisfy the positive
minimum principle on nonnegative smooth tests vanishing near the origin.
This statement holds in every d>=1 and every 0<sigma<2.

Proof. The signed Levy measure in JAO2 is

    m_tau=kappa(tau) (A_tau^diag)_# nu
                + kappa'(tau) int_0^tau (A_r^diag)_#nu dr.    (JAO3)

Take a compact ball E_0 in R^d bounded away from zero, with positive
nu mass, and set E=A_tau^diag E_0. The first measure gives E positive
finite mass. For r!=tau, the second diagonal plane intersects E nowhere:
if (r w,w)=(tau u,u), then w=u!=0 forces r=tau. Consequently

    int_0^tau (A_r^diag)_#nu(E)dr=0.                         (JAO4)

Both measures are locally finite in a fixed compact neighborhood of E
bounded away from zero. Choose smooth functions chi_n between zero and
one, equal to one on E, supported in neighborhoods decreasing to E.
The averaged measure of those supports tends to zero by continuity of
finite measures from above; the endpoint measure stays at least nu(E_0).
Thus int chi_n dm_tau>0 for all sufficiently large n, regardless of the
finite sign or magnitude of kappa'. Since chi_n vanishes near zero,

    (-A_tau)chi_n(0)=-int chi_n dm_tau<0.

A Markov generator acting at a global minimum zero of a nonnegative test
must give a nonnegative number: this follows directly by differentiating
its positivity-preserving semigroup at time zero. Hence -A_tau cannot
be such a generator. Every integral used here is away from the Levy
singularity, so no compensation convention enters the argument. QED.

The obstruction is a positive ENDPOINT diagonal measure. An absolutely
continuous average of the earlier diagonal measures cannot remove it.
For sigma<2, domination of the Fourier symbol is weaker than domination
of this jump measure; the next section makes that distinction quantitative.

## 3. A sharp endpoint-to-average spectral inequality

Define k_sigma as the unique number in (0,1) solving

    sigma k_sigma^(sigma+1)+(sigma+1)k_sigma^sigma=1,

and put

    B_sigma=k_sigma^(-sigma)=sigma+1+sigma k_sigma.           (JAO5)

Then B_sigma>sigma+1. For all xi,eta in R^d and tau>0,

    psi(tau xi+eta)
       <=(B_sigma/tau) int_0^tau psi(r xi+eta)dr,             (JAO6)

and B_sigma is the optimal dimension-independent constant.

Proof. Rescale r=tau s. If e=tau xi+eta=0, the claim is immediate.
Otherwise divide by |e| and project onto e/|e|. Projection only decreases
the norm inside the denominator, and turns the endpoint into one. It is
therefore enough to minimize

    int_0^1 |a+b s|^sigma ds,       a+b=1.                  (JAO7)

A zero outside [0,1] cannot improve the best value at a zero at zero:
for b<=0 the affine function is at least one, and for 0<b<=1 the
integral decreases to 1/(sigma+1). If b>1, write b=1+k and a=-k,
k>0. The integral is

    F_sigma(k)=(1+k^(sigma+1))/((sigma+1)(1+k)).             (JAO8)

Its derivative has the sign of
sigma k^(sigma+1)+(sigma+1)k^sigma-1. This expression is strictly
increasing from -1 to infinity. It is already positive at k=1,
so there is exactly one minimizer k_sigma in (0,1). At that point
the defining equation gives F_sigma(k_sigma)=k_sigma^sigma.
This proves JAO6. Equality is obtained with parallel vectors
eta=-k_sigma e and tau xi=(1+k_sigma)e. QED.

For calibration, B_1=1+sqrt(2). The same scalar formula extends to
sigma=2 and gives B_2=4, though JAO-A is specifically a jump statement.
These calibrations are exact algebra, not numerical evidence.

## 4. Even quadratic-form reversal destroys spatial resolution

Set b(tau)=-tau kappa'(tau)/kappa(tau). From JAO1,

    partial_tau Phi_tau
      =kappa(tau)[psi(tau xi+eta)
                      -(b(tau)/tau) int_0^tau psi(r xi+eta)dr].
                                                                  (JAO9)

Thus partial_tau Phi_tau<=0 for EVERY frequency pair if and only if

    b(tau)>=B_sigma.                                      (JAO10)

Necessity follows from the equality frequencies in JAO6; sufficiency
is JAO6 itself. This is the exact condition for reversing the reference
noise's translation-invariant L2 quadratic-form sign. It does NOT make
-A_tau a Markov generator when 0<sigma<2, by JAO-A.

Suppose JAO10 holds throughout (0,tau_0]. Integrating the logarithmic
amplitude derivative yields

    kappa(tau)>=kappa(tau_0)(tau_0/tau)^B_sigma.             (JAO11)

The spatial marginal of the reference noise has stable scale

    ell_x(tau)=[kappa(tau)tau^(sigma+1)/(sigma+1)]^(1/sigma).
                                                                  (JAO12)

Since B_sigma>sigma+1, JAO11 implies ell_x(tau)->infinity as tau->0.
It cannot satisfy the vanishing displacement needed by MSO16's original
spatial classifier. This excludes a uniform all-frequency amplitude
reversal compatible with the native fine face.

If only the spatial noise is kept, eta=0 and the sharp threshold in
JAO10 is merely sigma+1. At that borderline ell_x is constant; for
larger b it grows. Thus deleting the velocity observation does not
supply a vanishing-noise version of this monotonicity mechanism either.

## 5. What remains available

JAO does not refute MSO's exact fixed-amplitude cancellation, its literal
source floor, or its constant fine budget. It does not bound the residual
q-kappa covariance. It also does not rule out amplitude averages whose
boundary terms are retained, incomplete frequency estimates paired with
native information, or a genuinely signed source-to-fine estimate.

It rules out the particular universal assertion that decreasing the
reference amplitude as a function of reverse time can turn its whole
joint observation derivative into a favorable Markov generator. Even
the weaker uniform Fourier quadratic-form version requires amplitude
growth incompatible with a spatially resolving fine observation.

The next useful amplitude calculation must therefore retain the actual
coefficient/color covariance and exploit the native future reward or
source chronology; an all-prior observation-ordering claim is unavailable.

Exact source used: MSO v1,
`c7ed0808b0f05f3187ccd2900dc006113aba70d4`,
[matched reference observation](matched_joint_stable_observation_and_coevolving_terminal_weight.md).
The proofs above are direct and import no external regularity theorem.
