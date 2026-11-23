# Independent audit of the universal score superpotential and copy defect

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: USP37,
`../notes/potential_universal_score_superpotential_and_copy_defect.md`,
complete frozen Git blob **066544f4eded3babe505acc900ebde741d4d5edb**.

**Verdict: NO_GAP_FOUND in the explicit superpotential, its stated
moment bounds, and the finite-cutoff product/copy identities.** This is
an independent written reconstruction, not formal verification. No
weighted complete-current lower bound or target conclusion is established.

## 1. Exact sources inspected

I read the complete candidate and reread the complete exact TPD26 source
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, including its explicit
Student barrier and pointwise all-row differential inequality. I previously
read and independently audited the exact GSC37 source
`ce1767a307c609feac6bdcec4697eb7304b337fa`; that review is
`challenge_audit_gaussian_negative_kernel_score_clock.md`, blob
`d8ad894ad275ba2a946f26cacf4f71138077be3b`.
RTO's own-time covariance convention, CFC's scaled moments, and the
NFR finite-increment comparison were read in their declared exact versions
in this window. The present review reconstructs the new universal
construction and the modified-kernel formulas directly.

## 2. Universal projected barriers, without a value-function premise

For each fixed future u and fixed covariance realization, Pi_u is a fixed
linear map of free phase. Its action on a physical mark at time t is

    Pi_u L_t=[1+(c_u/h_u)(u-t)]I=b_u(t)I.

There is no time derivative of c_u or kappa_u in this calculation.
Because t<=u and c_u>=1, b_u(t)>=1. Differentiation of the actual clock
ell_(t,u) gives -b_u(t)^sigma. Stable scaling gives the same factor
b_u(t)^sigma in the projected generator, with a rescaled even row in
the same ellipticity interval. The TPD pointwise supersolution thus gives
(partial_t+L_q)B_(u,N)<=0 for EVERY admitted row, including a row that
depends on the full actual source. This verifies U6 without assuming a
new Bellman equation or a differentiable stochastic control value.

The dyadic terminal ball sum dominates the soft score by choosing the
first radius above its argument. Splitting that sum at
2^j/kappa_u comparable to (u-t)^(1/sigma), and using any b_0 strictly
below both r and the TPD power, proves U5. The strict inequalities avoid
a borderline logarithm. The structural upper-row normalization in TPD's
clock is absorbed into the displayed constants, as declared.

Differentiating the lower endpoint of U7 produces the negative current
clock. The remaining integral has nonpositive full-row drift by U6.
This proves U8 with the true full receiving values.

## 3. Regularity and honest endpoint limits

At a fixed positive terminal-age cutoff, the realized future covariance
has a positive lower eigenvalue and a finite upper eigenvalue on the
compact time band. Thus kappa_u and the projection coefficients are
pathwise bounded there. The Student radii are bounded below, and their
dyadic derivative sums converge. The potential is smooth in phase and
absolutely continuous in time; the possible jumps of the frozen-u
coefficients are integrated rather than differentiated.

Its bounded second derivatives pay the small stable marks, and its
boundedness pays the large tails. The finite-cutoff full Dynkin formula
is therefore legitimate. The process P_N^epsilon plus the accumulated
clock has nonpositive drift and keeps its nonnegative true endpoint.
The monotone terminal-cutoff passage is valid at an integrable entrance.
It does not provide a classical age-zero field or an unproved uniform
bound on a supremum over all terminally shrinking start times.

## 4. The random bound and its exact quantifiers

After U5, the uniform-source bound is exactly U9. If v=(u-t)/(T-t),
its deterministic majorant after taking an Lp observer norm is a constant
times

    (T-u)^(-1)min(1,[(T-u)/(u-t)]^(b_0/sigma)).

The corresponding integral is finite: near u=t its first branch is
bounded on that end, and near u=T its power is
(T-u)^(-1+b_0/sigma), which is integrable. More explicitly,
the Lp norm of g^(sigma/2)min(1,a g^(-b_0/2)) is bounded by the
minimum of the two separate moment bounds. CFC supplies each required
finite moment. Minkowski then proves U10 without independence of
covariances at different times.

The candidate correctly distinguishes sup_t E B_N(t)^p from
E sup_t B_N(t)^p. It also does not infer exponential moments or a
uniform positive lower bound for each realized kernel mass.

Universality of the barrier makes P depend only on the relative free
phase e, so k=K exp(-gamma P) is a genuine convolution kernel. Its
mass is source-independent. The bound P<=B gives m_N>=exp(-gamma B),
and Jensen yields the stated positive averaged mass. No inverse-mass
bound follows from these finite positive moments.

## 5. Boundary-mark invariance and the modified observable

A variance mark inserted exactly at t enters Gamma_t but not Gamma_u
for any u>t. U7 uses only these latter covariances, except for a
Lebesgue-null lower endpoint. Therefore U12 is exact for the own-time
cap. The claim would not follow for a cap that rescales all remaining
marks whenever t changes; that alternative is expressly excluded.

For the proposed functional, differentiating N_k gives the two Euler
coefficients exp(theta_k) and exp(-theta_k). Differentiating m_N Uhat
supplies exactly the last term -2sqrt(ghat_0 ghat_1). Thus U14 is the
nonnegative L_0 first variation, and it includes the kernel mass
variation. The unweighted gray penalty has no such variation. U15
then follows for the explicit weight-time derivative.

At fixed positive m_N, dividing the entire Jensen-gap part by m_N
turns k into a probability convolution and the gray coefficient into
R/m_N>=R. NFR's finite-increment channel argument can be used in this
normalization. This does not transfer raw optimality to a new functional,
nor does it bound the additional time/copy terms. The source-gradient
sign follows from the fixed ratio band and sufficiently large structural R.

## 6. Exact copy and product defects

U12 means the actual boundary addition changes K to K*G while leaving
the current relative weight fixed. Subtracting the convolution of the
whole old kernel gives exactly

    D_b(e)=int G_b(du)K(e-u)[w(e)-w(e-u)].

The total mass of this signed quantity need not vanish. Linear
interpolation of the two positive kernels permits differentiation with
the actual intermediate decisions theta_s and proves U17. Substitution
of the unmodified Gaussian decision, or of just the initial weighted
decision into this exact difference, would be a different statement.

The full product identity U18 includes the paired mixed increment.
At the finite cutoff it is O(|v|^2) at small marks and bounded in the
large tail. For w=exp(-gamma P), the exact convex remainder is
w(exp(u)-1-u), where u=-gamma(P'-P). Adding the mixed term gives

    K w [x(exp(u)-1)-u],  x=K'/K,

which verifies U20 with its sign and compensation. This combined
integrand is quadratic at the small core; its uncompensated linear
pieces cannot separately be integrated for sigma>=1.

Finally U8 gives the favorable gamma K w a_N term, but leaves U20 in
U21. The unrestricted scalar minimum is log x+1-x, and after adding
the physical incoming term it is log x. The Gaussian logarithm has a
quadratic full stable tail, whose integral diverges for sigma<2. The
candidate correctly refuses that invalid tail replacement.

## 7. What this audit does not promote

The random uniform-source bound is not deterministic and is not an
all-time maximal bound. An amplitude chosen as a function of it needs
its own time/copy identities. Positive averaged kernel mass alone does
not preserve the original coarse entrance or native negative face
without the corresponding modified-functional estimates.

The actual copy is not convolution of the weighted kernel, and the
signed mixed receiving term remains. Neither the universal source
inequality for P nor CPC37's later unweighted copy comparison removes
these terms automatically. The candidate supplies a precise finite
framework for the next calculation and leaves that calculation open.
