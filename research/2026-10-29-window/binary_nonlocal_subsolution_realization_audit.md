# Independent audit of the nonlocal subsolution-to-law bridge

Date: 2026-10-29. Reviewer: `/root/binary_current`.

**Candidate version:** `root_nonlocal_subsolution_realization.md`, exact
Git blob `e0d60aaaa37b3b0b3fa403748f12b392847bdce1`.

**Scope:** NSR2's exact-coefficient bounded-potential construction and
NSR3--5's scalar-class finite-source construction, including the external
superposition interface, signs, compensation, smooth approximation,
actual-law compactness, and density domination. No particular homogeneous
density or tempering calculation is audited here.

**Verdict:** NO_GAP_FOUND under the explicitly stated hypotheses. This is
written independent mathematical scrutiny, not formal verification or
external certification. A finite-horizon use of the cited global-time
theorem is made explicit below; it requires no additional hypothesis.

## NSA1. Primary theorem checked in its own source

I opened the author-hosted preprint of Rockner--Xie--Zhang,
[Superposition principle for non-local Fokker--Planck--Kolmogorov operators](https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf),
and read Definition 1.1, (1.18)--(1.20), Theorem 1.5, and Remark 1.6
on printed pages 4--6. The theorem represents a narrowly continuous
probability weak solution by a cadlag martingale law. Its uniform
growth assumption bounds the small-jump quadratic rate divided by
1+|z|^2, the drift divided by 1+|z|, and the large-jump logarithmic
rate with denominator 1+|z| inside the logarithm. No ellipticity or
nondegeneracy of the full phase jump measure is required. Remark 1.6
supplies the weak-solution integrability condition from these bounds.

The physical vertical stable measure satisfies them: its small-jump
quadratic integral and its large-jump logarithmic integral are finite,
uniformly under lambda<=a<=Lambda; the kinetic drift is linear. For
the cemetery extension the full, nonsymmetric logarithmic condition
(1.19), not only the symmetric variant (1.20), must be used. It is
also satisfied as checked next.

## NSA2. Killed curve and cemetery generator

Write C=||B||_infinity and r=C+B. The equation L_a* q=Bq gives

    partial_t(e^(-Ct)q)=L_a*(e^(-Ct)q)-r e^(-Ct)q.

The assumption integral Bq=0 implies integral r q=C. Thus the lost
active mass is exactly C e^(-Ct), agreeing with the derivative of
the proposed inactive mass 1-e^(-Ct). Both signs are correct.

In the enlarged space the active point is zbar=(z,1), the cemetery
point is zero, and the killing increment is -zbar. Its norm is at
least one. Choose a truncation radius ell<min(1,1/sqrt(2)); this is
permitted in the cited theorem. Then no part of this jump is
compensated. Its contribution to the large-jump growth integral is

    r(z) log(1+|zbar|/(1+|zbar|)) <=2C log 2.

The physical vertical measure stays symmetric, so changing its
truncation radius introduces no drift. The physical drift is
(v,0,0), restricted to the active plane, and has linear growth.
All extended coefficients are Borel. Outside the active plane they
vanish. The displayed active-plus-cemetery probability curve is
narrowly continuous and solves the extended weak equation for every
compact smooth test. Ordinary RXZ superposition therefore applies.

The union of the active plane and the cemetery point is closed.
One-time support and cadlag paths put the process there at all
times, using rational times and right continuity. Local coordinate
and jump tests identify the flag characteristics: it has only a
1-to-0 jump, at rate r(Z_t) while active, and no motion after that.
This supplies the flag compensator used in NSR2, rather than assuming
that a law with the displayed marginals automatically has that flag
dynamics.

## NSA3. Inverse survival is a bounded true martingale

Let H be the active indicator and tau its killing time. The product
rule gives

    D_t=H_t exp(integral_0^(t wedge tau)r(Z_s)ds),
    dD_t=-exp(integral_0^t r) [dN_t-r(Z_t)H_(t-)dt],

with the integrand stopped while active. Hence D is a local
martingale. The bounds 0<=r<=2C imply 0<=D_t<=exp(2CT), so it
is a true martingale of mean one on [0,T]. A likelihood that vanishes
on killed paths is allowed; strict equivalence of the two laws is
not needed.

Under weighting by D_T the killing event has probability zero.
At a physical velocity jump D has no jump; at the killing jump it
becomes zero. Applying the product rule to D_t phi(Z_t), with a
compact smooth physical test extended smoothly in the flag, cancels
exactly the term -r D_t phi. The surviving drift is D_t L_a phi.
Thus the weighted physical law has exactly the original Borel scalar
coefficient a and no killing or additional symmetric-truncation drift.

For every Borel set E at time t,

    P_t(E)=E[H_t exp(integral_0^t r(Z_s)ds)1_(Z_t in E)].

On active paths the weight lies in [1,exp(2Ct)], while the unweighted
active marginal is exp(-Ct)q. This yields the two-sided estimate
exp(-Ct)q<=P_t<=exp(Ct)q. Bounded r is essential to this particular
argument; the candidate correctly does not apply it to an unbounded
source-to-density ratio.

## NSA4. The sheared mollifier identity reconstructed

Use z'=(x',v') for the latent variable and z-z' for the mollifier
variable. Put g_t(x,v)=g_epsilon(x-tv,v). Then
partial_t g_t=-v.grad_x g_t. Direct convolution differentiation gives

    v.grad_x(q*g_t)
      =(v.grad_x q)*g_t+q*(v.grad_x g_t).

The second term uses the mollifier velocity, not the full observation
velocity. It cancels q*partial_t g_t. Therefore

    (partial_t+v.grad_x)(q*g_t)=(v.grad_x q)*g_t.

Since R=Cq+I_sigma(aq)-v.grad_x q, multiplication by exp(-Ct)
gives exactly

    (partial_t+v.grad_x)m_epsilon
          =I_sigma(a_epsilon m_epsilon)-R_epsilon.

There is no wrong transport sign or extra spatial drift. The stable
velocity operator commutes with phase convolution because it is
translation invariant. These convolutions are legitimate even when
q has only the stated subunit moment: q and aq are finite measures,
v.grad_x q is a tempered distribution, and the sheared Gaussian is
Schwartz on every fixed finite time interval. At a fixed point its
derivatives multiplied by any linear latent coordinate are bounded.

The ratio a_epsilon=((aq)*g_t)/(q*g_t) is smooth and locally
Lipschitz, with positive denominator and bounds lambda<=a_epsilon<=Lambda.
It has not been asserted to converge pointwise to a along the later
singular path-law limit.

## NSA5. Smooth stable dynamics and immigration

For a smooth a_epsilon, the scalar amplitude
a_epsilon^(1/sigma) in a symmetric isotropic stable SDE realizes
exactly a_epsilon I_sigma. On compact phase-time regions the
amplitude is Lipschitz. The compensated small-jump integral has a
finite second-moment kernel, so localized Picard estimates apply.
Large jumps have finite rate and can be interlaced. Changing from
the reference-mark cutoff to a physical-jump cutoff adds an integral
of an odd function over a symmetric annulus, hence adds zero drift.
Bounded amplitude and linear transport give nonexplosion. This
justifies the transition family used to propagate R_epsilon.

Let S_t be its immigration term in NSR4.2. For a compact smooth
test phi the transition martingale identity and Fubini give

    S_t(phi)=integral_0^t R_s(phi)ds
                         +integral_0^t S_r(L_r phi)dr.

The generator of such a test is bounded globally, uniformly over
the scalar ellipticity interval. Thus finite source mass suffices
for these interchanges; a source beta moment is not an extra
assumption needed at this step. Adding the equation for m cancels
the negative source and produces the conservative forward equation.
The mass is

    exp(-Ct)+integral_0^t C exp(-Cs)ds=1.

Continuity of the smooth transition law, the sheared Gaussian curve,
and finite source mass give narrow continuity. RXZ therefore yields
an actual law with exactly these marginals, and in particular with
nu_(epsilon,t)>=exp(-Ct)(q*g_(epsilon,t)). No comparison theorem
for the original rough coefficient has been inserted.

## NSA6. Controlled compactness and actual characteristics

The initial Gaussian convolutions have uniformly bounded beta moments
for 0<epsilon<=1. Split velocity jumps at radius one. The small
part has bounded expected quadratic variation, and the large part
has bounded rate and finite beta moment. With beta<=1, these give
a uniform maximal beta moment; X is its velocity integral. A split
at an arbitrary radius gives the stated stopping-time increment
bound and hence Aldous tightness and compact containment. The same
uniform time increment control excludes fixed deterministic jumps
in a limit.

The relaxed scalar controls have compact value space and fixed time
marginal dt. In a joint Skorokhod representation, phase convergence
holds for almost every time. For a compact smooth phi,

    A^c phi(z)=v.grad_x phi(z)+c I_sigma phi(z)

is bounded and jointly continuous. First replace Z_epsilon by Z
in its time integral using bounded convergence, uniformly in c.
Then weak convergence of the control measure applies to the
remaining integrand: its time discontinuities lie among the
countably many jumps of Z, and every control measure has atomless
time marginal. This supplies the integrated-generator passage.
The same observation makes deterministic-time control-prefix
functionals continuous and permits bounded past tests to pass the
martingale identity.

The barycenter of the limiting control measure has a predictable
version. Concretely, left time averages of its bounded scalar
coordinate are continuous adapted processes and converge almost
everywhere to that barycenter. Because the generator is affine in
c, this barycenter is the actual multiplier in [lambda,Lambda].
Coordinate and jump tests give X'=V and zero symmetric velocity
drift. The small-jump second-moment bound C r^(2-sigma) tends to
zero, so no Brownian velocity covariance is hidden in the limit.

The lower measures converge to exp(-Ct)q at each deterministic t.
The absence of fixed jumps permits the corresponding marginal
passage, giving P_t>=exp(-Ct)q for every t. The argument is an
actual-law domination result, not just a formal forward subsolution.

## NSA7. State averaging and finite-horizon convention

Conditioning the scalar flux a_t dt P(domega) on (t,Z_t) gives
a Borel scalar coefficient abar(t,z) with the same bounds. The
unchanged marginals solve its forward equation because the scalar
generator is affine. A further RXZ application then gives a
time-and-state realization with those marginals. This operation
does not identify abar with the original a, and the candidate
correctly makes no such assertion.

The cited theorem is written on global time, whereas the compactness
law can first be obtained on [0,T]. To apply its literal formulation,
extend the marginal curve after T by the ordinary constant-coefficient
kinetic stable evolution from P_T, and set abar=lambda there. The
extended curve is narrowly continuous, solves the extended forward
equation, and satisfies the same growth bounds. Restrict the resulting
superposition law back to [0,T]. This supplies the finite-horizon
version used in NSR without another existence or uniqueness premise.

The conclusion remains limited to the stated density/occupation
diagnostics. It supplies neither a conserved spatial binary label
nor a classical solution contradicting the exact regularity target.
