# An entropy-independent bound for the observed collision remainder

Date: 2026-10-30. Author: /root/fractional_flux.
Status: written proof, independent review requested. This pays a signed
collision term with its exact coefficient, not the unresolved spatial
transport or birth-trace terms.

## 1. Setting and observation

Let mu and nu be two finite positive phase measures, with nu<=M mu for a
finite M. They may include retained history. Their collision rows may be
DIFFERENT predictable rows k_m and k_n, each increment-even and satisfying
lambda<=k_i<=Lambda against |w|^(-d-sigma)dw, 0<sigma<2. No same-row or
Markov identification is assumed in the statement.

Apply a common nonnegative convolution in physical time and position,
if needed, and convolve in velocity with the d-dimensional Cauchy density

    p_R(y)=c_d R (R^2+|y|^2)^(-(d+1)/2), R>0.

Write m_R and n_R for the resulting densities and r=n_R/m_R. One may use
a strictly positive spacetime Gaussian so these are positive when the
original masses are nonzero. Then 0<r<=M. Zero-mass cases are trivial.
Every physical boundary or source term created by time/space truncation
is retained separately; the estimate below concerns collisions only.

At the observed point z, define

    q_m(z,w)=S_R(k_m(.,w)mu)(z)/m_R(z),
    q_n(z,w)=S_R(k_n(.,w)nu)(z)/n_R(z),                (OCE1)

where S_R is the entire common observation operator. Positivity gives
lambda<=q_i<=Lambda, and both rows remain even in w. Convolution commutes
with velocity translation, so the exact observed collision terms are
L_(q_m)^*m_R and L_(q_n)^*n_R. Conditioning the rows in (OCE1) does not
assert equality of the two rows or uniqueness of any martingale problem.

## 2. Uniform derivatives of the log ratio

The Cauchy kernel has

    |grad p_R|<=C R^(-1)p_R,
    |D^2 p_R|<=C R^(-2)p_R,

and, for every y,w,

    p_R(y+w)/p_R(y)
          <=C(1+|w|/R)^(d+1),                       (OCE2)

with the reverse ratio bounded in the same way. Positive convolution
preserves the first two relative derivative bounds and (OCE2). Taking
the derivative of a logarithm therefore gives

    |grad_v log r|<=C/R,
    |D_v^2 log r|<=C/R^2,

    |D_w log r|
       <=C |w|^2/R^2,                     |w|<=R,
       <=C log(2+|w|/R),                  |w|>R.     (OCE3)

These constants do not depend on M, the entropy, either measure, or its
velocity moments. The same bounds hold after any further common positive
observation in the base variables, since the velocity kernel is unchanged.

## 3. Exact signed relative-entropy split

For Phi(r)=r log r-r+1, the collision contribution to the derivative of
integral m_R Phi(r) is

    C_R=integral n_R L_(q_n)log r
                  +m_R L_(q_m)(1-r).

Insert and subtract q_m in the first term. The common-row part is exactly

    -integral m_R(z)q_m(z,w)
       [r(z+w)-r(z)-r(z)log(r(z+w)/r(z))]nu(dw)dz,

which is nonpositive. The remainder is

    integral n_R (L_(q_n)-L_(q_m))log r.              (OCE4)

Evenness permits the centered difference formula for this last integral.
By (OCE3),

    |(L_(q_n)-L_(q_m))log r|
       <=C integral min-type-bound-in-(OCE3) nu(dw)
       <=C R^(-sigma).

Hence the exact one-sided estimate is

    C_R<=C R^(-sigma) nu(total).                     (OCE5)

There is NO factor H(n_R|m_R), log M, M, or a norm of coefficient derivatives.
The nonpositive common-row dissipation was kept before estimating the
remainder. Estimating the two signed forward terms separately would lose
this gain.

The jump integrals can first be truncated to finite even annuli. Their
common-row sign is exact there. Small-mark convergence follows from the
uniform second-derivative bounds. The large-mark remainder uses the
logarithmic increment bound in (OCE3), whose stable integral is finite.
For the common-row dissipation, the cap r<=M makes its large-mark integral
finite, while the small-mark expression is bounded by C r|w|^2/R^2.
Thus the displayed identity and upper bound pass to full marks. General
finite spatial measures are handled by the stated common observation;
no raw phase density is invoked.

## 4. A smooth truncated entropy compatible with age damping

The literal derivative (log(r/A))_+ has a kink. To avoid an unpaid small-
mark cusp at orders sigma>=1, fix a smooth nondecreasing function psi on R
such that psi(u)=0 for u<=0, psi(u)=u for u>=1, 0<=psi(u)<=u_+, and
psi',psi'' are bounded.
For example use psi(u)=u eta(u) with a smooth nondecreasing cutoff eta that
is zero on u<=0 and one on u>=1. For A>=1 define

    Phi_A(r)=integral_A^r psi(log(u/A))du for r>A,
    Phi_A(r)=0 for r<=A.                              (OCE6)

It is smooth and convex, with derivative Phi_A'(r)=psi(log(r/A)). It differs
from the usual truncated perspective entropy by at most C A pointwise;
for fixed A, the corresponding local integrals differ by a fixed finite
multiple of the base mass. Thus divergence of the original RSE entropy
is preserved.

For a common row the convex perspective collision term is nonpositive:
its negative integrand is the Bregman remainder

    Phi_A(r(z))-Phi_A(r(z+w))
                     -Phi_A'(r(z+w))[r(z)-r(z+w)].

The different-row remainder is integral n_R(L_(q_n)-L_(q_m))Phi_A'(r).
The chain rule, (OCE3), and the bounded first two derivatives of psi give
the SAME small-mark bound C|w|^2/R^2. Its global Lipschitz constant gives
the same large-mark logarithmic bound. Consequently (OCE5) holds for this
smooth truncated entropy, with a constant independent of A and M.

For the exact age source (lambda0-n)/h, if lambda0<=A m, convexity and
Phi_A(A)=0 give

    (lambda0/m-r)Phi_A'(r)
       <=(A-r)Phi_A'(r)<=-Phi_A(r).

Thus this smooth replacement retains RAD's favorable damping -E_A/h.
The denominator's nonnegative source is favorable as well, since
Phi_A-r Phi_A'<=0. These observations do NOT assert the required phase
source domination for the actually velocity-observed source; they only
verify that the smooth entropy introduces no new age-algebra gap.

## 5. An age-dependent Cauchy observation has favorable extra sign

The Cauchy kernels satisfy p_R*p_S=p_(R+S), as follows from their Fourier
transform exp(-R|eta|). At fixed latent measures, every convex perspective
entropy decreases when the same observation is further convolved.
Therefore its derivative with respect to increasing R is nonpositive,
whenever it is represented by the corresponding smooth derivative, and
otherwise in the distributional monotonicity sense.

If an age calculation uses R(h)=h^(1/sigma), the contribution caused solely
by changing this common velocity observation with h is consequently
nonpositive. The collision bound (OCE5) then becomes

    C_(R(h))<=C nu_h(total)/h.                        (OCE7)

For normalized recent cohorts with uniformly bounded mass this is exactly
an at-most-logarithmic age-integrated upper bound. The favorable scale
sign does not cover terms from changing the latent cohort itself; those
belong to its exact age equation.

## 6. What is and is not paid for EPD

This proves an admissible C/h estimate for the SIGNED COLLISION remainder
of the velocity-observed phase entropy, even if old and recent histories
lead to different conditional rows. It also pays the additional common-
scale derivative. EPD concerns the purely spatial entropy and its signed
transport commutator plus boundary flux. Passing from this phase estimate
to that identity remains an obligation.

In particular, the observed current is S_R(v mu), not v m_R. The analogous
recent current is S_R(v nu), and their transport commutator remains. The
Cauchy observation has no second moment, so VOC's finite-variance estimate
does not apply to it. The bounded BASE self-source is not automatically a
uniformly bounded PHASE self-source after an age-dependent velocity
observation. Its birth trace and any conditional-velocity entropy must be
kept explicitly. No interchange of the fixed-age smoothing limit and the
age-to-zero limit has been made.

Primary-source context inspected: Hao--Zhang, arXiv:2609.15534v1, section
2.1, uses a local finite-matrix posterior. The proof above is a separate
nonlocal relative-entropy calculation and does not invoke that theorem.

## 7. Truncated-row scope used by GMS

The proof in fact uses only 0<=k_i<=Lambda and increment evenness. The
common-row entropy dissipation needs nonnegativity, and the different-row
term uses only the uniform upper bound. Thus all conclusions remain valid
when the two rows vanish outside one fixed increment ball, as in GMS,
or more generally with no positive lower bound. No lower-bound consequence
such as coercivity or mixing is included in this extension.
