# Critical mark Sobolev regularity pays reciprocal entropy at every order

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete analytic extension and proper-class corollary;
independent audit requested. The unrestricted target remains unresolved.

Sources: REO, `trace_reciprocal_equivalence_occupation.md`,
`e14dfb936ab8fd0987671d4e1adad8a5cf880479`, independently audited in
`coupling_audit_reciprocal_equivalence_occupation.md`,
`afe5f0c865eb6f02ff1dcd79b90b027929ca9b87`; RSH,
`root_reciprocal_sparse_local_holder.md`,
`0068a879fb27a210bcb8cea35635da2ae98b4b0f`, with normalization/closure
audit `coupling_audit_reciprocal_sparse_holder.md`,
`872ed1d05fc93e5d88b5dc8fbf9305c1c641085c`.
The original-classical chain of RSH retains its separate binary audit.
BCS is `trace_bounded_copy_spectrum_uniform_occupation.md`,
`9787c61555d466c8384379df896b0bb8ee569412`.

## CMS1. Hypotheses and the uniform entropy statement

Fix 0<sigma<2, Q>2, a0>epsilon>0, and a positive compact reciprocal
velocity interval K. Let ONE common bounded Borel even profile rho
satisfy

    0<=rho<=1,       supp rho subset {1<=|u|<=2},
    rho in H^(sigma/2)(R).

There is no required classical derivative. For any M0>0 put
M_j=M0 Q^j, j>=1, and for arbitrary numbers |c_j|<=1 set

    a(z)=a0+epsilon sum_j c_j rho(M_j z),
    psi_r(z)=rz/(r+z),
    q_r(z)=|1+z/r|^(sigma-1) a(psi_r(z)),   r in K.

The sum has at most one nonzero term at almost every mark. Its
state/clock-dependent coefficients c_j may be arbitrary measurable
functions; this lemma freezes that state during the mark comparison.
All claims are uniform in those coefficients and in M0.

There is a finite constant C, depending only on the fixed data and
the H^(sigma/2) norm of rho, such that

    int [q_r log(q_r/a)-q_r+a]nu <= C,
    int [a log(a/q_r)-a+q_r]nu <= C,                  (CMS1.1)
    nu(dz)=|z|^(-1-sigma)dz.

The truncated first-moment difference int_(|z|<=1)|z||q_r-a|nu is
finite uniformly as well. The pole is interpreted as in REO; its
value at the single mark z=-r is immaterial.

The common profile across shells is essential to the following
critical-norm summation. A merely uniform H^(sigma/2) bound on
unrelated profiles rho_j is not asserted to suffice.

## CMS2. Reciprocal conjugacy turns the mark error into translation

Choose delta>0 small relative to the minimum of K. On |z|<=delta,
the Jacobian factor differs from one by O(|z|) and is bounded above
and below. Thus it suffices to bound

    int_(|z|<=delta)|a(psi_r(z))-a(z)|^2 nu(dz).       (CMS2.1)

At each mark at most two indices contribute to this difference,
because each of a(z) and a(psi_r(z)) has at most one active shell.
Consequently its square is bounded by

    2epsilon^2 sum_j |rho(M_j psi_r(z))-rho(M_j z)|^2.

For any contributing shell, M_j is bounded below by c/delta. With
u=M_j z and t_j=1/(M_j r), its contribution before the factor
2epsilon^2 is bounded by

    M_j^sigma int |rho(u/(1+t_j u))-rho(u)|^2
                                      |u|^(-1-sigma)du.  (CMS2.2)

Only u in a fixed enlarged annulus, bounded away from zero and
infinity, can contribute, since t_j is small. Define

    f(y)=rho(1/y) for y!=0,       f(0)=0.

This is supported in 1/2<=|y|<=1. The substitution y=1/u gives the
EXACT identity

    rho(u/(1+t_j u))-rho(u)=f(y+t_j)-f(y),
    |u|^(-1-sigma)du=|y|^(sigma-1)dy.

The weight is uniformly bounded on the contributing enlarged annulus.
Thus CMS2.2 is at most

    C M_j^sigma ||f(.+1/(M_j r))-f||_2^2.             (CMS2.3)

There is no differentiation of rho or of the state coefficients.
All null-set choices of the Borel profile give the same integrals.

## CMS3. One critical Sobolev seminorm pays the entire geometric sum

For every real xi and every r in K,

    sum_(j>=1) M_j^sigma
                |exp(i xi/(M_j r))-1|^2 <= C |xi|^sigma. (CMS3.1)

Indeed write t_j=1/(M_j r). For |xi|t_j<=1, use the square bound
|xi|^2 t_j^2 and sum the geometric powers t_j^(2-sigma). For
|xi|t_j>1, use the bound four and sum t_j^(-sigma). Both sums are
at most C|xi|^sigma; the conversion M_j^sigma=r^(-sigma)t_j^(-sigma)
has a uniformly bounded factor. This proof is uniform in M0 and
allows either portion of the geometric sequence to be empty.

Plancherel and nonnegative summation therefore give

    sum_j M_j^sigma ||f(.+1/(M_j r))-f||_2^2
                         <= C ||f||_(homogeneous H^(sigma/2))^2.
                                                               (CMS3.2)

Inversion on the fixed positive and negative annuli preserves the
inhomogeneous H^theta class for 0<theta<1. Here is the needed elementary
justification: on a larger annulus containing the support, inversion
has bounded Jacobian and is bi-Lipschitz, so the Gagliardo double
integral with denominator |y-y'|^(1+2theta) is bounded by the
corresponding integral for rho. Interactions outside that larger
annulus are separated from the support and bounded by the L2 norm.
The converse follows by the same involution. Thus

    ||f||_(H^(sigma/2)) <= C ||rho||_(H^(sigma/2)).

Combining CMS2--3 proves CMS2.1 with a uniform constant. The scalar
Jacobian contribution costs int_(|z|<=delta) z^2 nu(dz), which is
finite for sigma<2. Hence

    int_(|z|<=delta)|q_r-a|^2 nu <= C.                 (CMS3.3)

Both rows are uniformly comparable to positive constants on these
small marks. Their two entropy integrands are consequently bounded
by C|q_r-a|^2. Their first-moment difference is bounded by

    (int_(|z|<=delta) z^2 nu)^(1/2)
                       (int_(|z|<=delta)|q_r-a|^2 nu)^(1/2).

Outside the small interval, boundedness of a alone pays exactly the
pole and tail integrals of REO2. No profile derivative was used there.
This proves all of CMS1.1 and the stated drift integrability.

## CMS4. True path equivalence and short-clock comparison

REO3--4 extend under these bounds. On small marks the ratio a/q_r is
bounded above and below by fixed positive constants, and its squared
deviation from one has uniformly finite rate by CMS3.3. It need not
be pointwise 1+O(z). Choose the clamp level larger than those fixed
ratio bounds; all subsequent clamped likelihoods then agree on the
whole small-mark region. The remaining marks have finite rates.

The uniform entropy estimate gives the same Z log Z uniform
integrability. The small-mark log is square-integrable and its
quadratic correction integrable. The finite large-mark product has
the same log bounds at the pole and infinity as REO. The likelihood
limit is a true strictly positive martingale, and both path entropies
on a clock interval of length L are at most CL.

The truncated reciprocal drift is the absolutely convergent integral
of z(q_r-a), paid by CMS3. The likelihood drift cancels it exactly.
Thus the exact target law, not a formal symmetric approximation,
is obtained. All arguments remain valid after past conditioning.

In particular a physical reciprocal-clock interval of length
O(ell^sigma) has path total-variation comparison error
O(ell^(sigma/2)). This is the error required by RSH3--4; a pointwise
small-mark Taylor estimate was stronger than necessary.

## CMS5. Extension of the reciprocal sparse local Holder class

In the complete RSH class, replace its fixed smooth profile hypothesis
by the fixed bounded even annular H^(sigma/2) hypothesis above. Retain
its a0,epsilon,B, supplied global extension, positive live cone, and
full-ambient continuity of each m_j outside a countable reset set.
Then the same local classical Holder conclusion follows, with constants
allowed to depend on a fixed bound for this Sobolev norm.

The changed original-classical interface is as follows. Although the
profile need not be pointwise continuous, a finite-head smooth-test
generator is continuous in its phase bases away from the reset levels.
For each shell its collision contribution can be written, up to the
bounded continuous coefficient and centered-difference factor, as

    M_j^sigma |v|^(-2sigma)
       int D_(v^2 u/M_j) phi(t,x,v) rho(u)|u|^(-1-sigma)du.

On the support of the velocity cutoff, v is separated from zero.
Dominated convergence on the fixed annulus proves the asserted phase
continuity. The prefactors and the cosine phases are continuous away
from the prescribed reset levels. The fine-shell tail remains bounded
by C||partial_vv phi||_infinity sum_(j>J0)M_j^(sigma-2), since only
boundedness of rho was used in that estimate. The whole test generator
is therefore continuous off the same countable set.

Consequently RSH2's finite-proposal construction, exact state-generator
passage, and upgrade of an a.e. classical equation defect at every
nonexceptional base remain valid. All profile-null representatives
define the same collision integrals. No phase density theorem is
inserted at this step.

The target remains BCS: at each mark its Fourier measure has variation
at most epsilon, its spatial digit cost is one, and arbitrary measurable
velocity frequencies and clock phases are allowed. CMS4 supplies the
small-clock entropy input. The exact unit-Jacobian normalization,
inner and outer conditional L2 limits, and local communication are then
the already audited RSH3--5. The inherited original-classical/contact
chain retains precisely its RSH scope.

This is a positive proper-class extension, not a claim that arbitrary
bounded mark profiles qualify. For instance an annular indicator is in
H^(sigma/2) exactly when sigma<1: near a jump its Gagliardo contribution
is comparable to the integral of r^(-sigma) at zero. Thus this critical
criterion includes the low-order raw-shell case while keeping its
borderline failure visible. It makes no assertion that failure of the
criterion forces failure of Holder regularity or of every possible
change of law.
