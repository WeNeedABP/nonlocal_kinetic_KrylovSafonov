# Independent audit of the shell-resonance singularity theorem

Date: 2026-10-28. Auditor: /root/source_geometry.
Reviewed source: `row_shell_resonance_pure_phase_singularity.md`, Git blob
`8f244906d70a0c2a365decf155a6e44f2c2261c4`.
Verdict: **NO_GAP_FOUND** in HPS1--6, within the stated actual-law inputs
from HLP/HLS. The resonance argument itself is reconstructed below.

## 1. Frequency separation and the constant mode

For an increment-even kernel, the generator of exp(iky) is its usual
negative cosine symbol. The j-th shell at k=n_j contributes

    e Q(1) exp(i n_j y) cos(n_j y)
       = (e Q(1)/2)[1+exp(2i n_j y)]

after division by n_j^sigma. Thus the displayed positive constant
d=e Q(1)/2 is exact. No other zero frequency occurs: M>=3 and
n_i=M^i imply |n_j-n_i|>=(1-1/M)n_j for i!=j.
The sum of the nonnegative shell symbols is bounded by the full stable
symbol, so the total absolute Fourier coefficient sum of the remainder
is bounded uniformly in j. Consequently the Riemann--Lebesgue argument
applies to EVERY L1 function, not merely to smooth functions or to
stationary densities. Neither Fourier independence nor a small
off-resonance estimate is used.

## 2. The product commutator really is lower order

Expanding the symmetric second difference gives exactly HPS3.1.
For small w its two terms are bounded respectively by C w^2 and
C |w| min(1,n_j|w|). The second integral is bounded for sigma<1,
logarithmic for sigma=1, and O(n_j^(sigma-1)) for sigma>1.
The first term and the large-jump integral are bounded uniformly.
All these bounds are o(n_j^sigma), for every 0<sigma<2.

Testing the forward equation against
n_j^(-sigma) phi(u,y) exp(i n_j y) is legitimate with compact
interior time support. Its time derivative is uniformly O(n_j^-sigma),
and pairing the test with a finite signed forcing measure has the same
bound. The commutator error therefore vanishes, leaving

    integral phi b_j dmu -> 0.

The sign convention in the distributional forward equation has no
bearing on this zero limit. Locally finite forcing and occupation are
handled on a larger compact interval containing the test support.

## 3. Isolating the AC part is legal here

The crucial additional fact is the UNIFORM bound on b_j. Smooth compact
tests are dense in L1 of the fixed Radon measure mu on a compact time
strip. Thus, for any bounded Borel psi on that strip, first approximate
psi in L1(mu) by one smooth test, uniformly in j, and then let j tend
to infinity. This proves integral psi b_j dmu -> 0.

Write mu=rho du dy+mu_s, choose a Lebesgue-null Borel carrier S of
mu_s, and take psi=1_(S^c) zeta(u). This removes mu_s without
restricting the original PDE to the AC component. The resonant constant
then yields d integral zeta rho, while every remaining term vanishes
by the Riemann--Lebesgue result in section 1. Since d>0 and rho>=0,
rho=0. The argument does not assume weak limits of singular measures
are singular; uniform domination by the SAME mu is precisely what
allows this extraction.

## 4. Actual kinetic lift and the null phase carrier

The relevant HLS3 construction was reread in full, as were HLP4's
actual focal lift and endpoint extension. HLS3 supplies a real-increment
actual law starting from smooth compact h, not just a forward measure.
The same construction works for the geometric shell list here: smooth
test generator tails are summable because sigma<2. The stronger
Fourier-bias hypotheses used for HLS's high-p conclusion are unnecessary
for this existence statement.

The deterministic clock tau is a C1 diffeomorphism with Jacobian
bounded above and below on every compact preterminal interval. If N is
the null operational spacetime carrier, then for almost every t its
section at tau(t) is a circle-null set. Its inverse image under
(x,v)->x+(T-t)v is phase-null, by Fubini in x with v fixed. A second
Fubini argument proves a null spacetime-phase carrier, while the
clock change transfers full occupation mass onto it. Countably many
compact preterminal intervals cover (0,T). Thus the entire phase
occupation is singular, not merely a positive submeasure.

The independent initial velocity still gives a spatial density bounded
by ||g||_infinity/(T-t). Smooth compact initial phase density and locally
bounded spatial density are therefore consistent with this conclusion.
No immutable spatial tag is constructed.

## 5. The receiver consequence has the claimed direction

For a finite mark channel with bounded density J(w), disintegrate the
original occupation as rho(t,x) dt dx pi_(t,x)(dv). The velocity receiver
has density

    r(t,x,u)=rho(t,x) integral J(u-v) pi_(t,x)(dv)
                 <= ||J||_infinity rho(t,x).

The finite-channel receiver is therefore full phase AC. One may choose
a nonzero smooth J supported on a fixed annulus and lying below the
stable lower bound, so it is a literal channel of the actual process.
If S is the null phase-occupation carrier, compensation gives zero
expected count of marked jumps whose postjump phase lies in S.
Nevertheless the whole original occupation, including any finite
postjump weighted occupation, remains carried by S. A null occupation
carrier need not be closed, so this is compatible with cadlag paths.

Thus no nonzero AC component of future phase occupation can be deduced
solely from the AC receiver and stable bounds. This does not disprove
spatial AC, a spatial L2 patch, or a solution-selected label principle.
The source explicitly retains those distinctions.

## 6. Scope retained

The theorem requires strict contrast e>0. It uses increment evenness,
not source--receiver symmetry. It is independent of the older KES
two-branch nonkinetic construction. The audit supplies no counterexample
to the original classical Holder target and no spatial immutable tag.
