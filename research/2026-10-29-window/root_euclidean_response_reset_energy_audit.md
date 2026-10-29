# Independent audit of real spatial overlap and its original reset-energy cost

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- ELR, `trace_euclidean_lacunary_actual_response.md`,
  `c7cb2d56595cebb6512c6ebaa792b043c3a2597b`.
- ACE, `trace_actual_phase_copy_energy_obstruction.md`,
  revised blob `884f2dc41b136f3baef6179e12e8d6b933d66782`.

**VERDICT: NO_GAP_FOUND**, within the explicitly imported actual-entropy
scope. The complete candidates and complete inherited TSR, LAR and EAD
were read. TSR/LAR's estimates and the new Euclidean and reset calculations
were reconstructed. EAD's upstream FRA/HFA/ISS analytic chain remains
an imported premise, rather than a new independent audit of that chain.

Exact inherited versions:

- TSR `8a3b85abace47cb09e57420bfe4725c7c62e374e`;
- LAR `99ad31d83f15277288aac5291f0271171cd9bf5d`;
- EAD `c768eb6483a15983af4500de266b21f73296f129`.

## 1. The spatial estimate genuinely takes place on the real line

The free causal response has the Euclidean integrated-stable kernel.
Its centered spatial translate has L1 norm bounded by
C min(1,|w|^2 s^(-2/sigma)); integration in lag gives C|w|^sigma.
For |xi|>=1, TSR's full characteristic, its ray Cauchy--Schwarz step,
and the bounded velocity-reference marginal give the stated L2 gain.
Truncating the lag at T only decreases that positive scalar kernel norm.

For |xi|<=1, bound the velocity Fourier restriction directly by the
weighted velocity L2 norm and use
|cos(s xi w)-1|<=C s^2 |xi|^2 |w|^2.
Integration over 0<s<T gives C_T|w|^2. This is dominated by
M^-sigma e_sigma(M) in both sigma regimes. There is no invalid
infinite-lag optimization at xi=0.

## 2. Entropy, old heads and real tails are all retained

EAD1 explicitly permits an arbitrary initial probability with a finite
positive moment, including atoms. A finite N-shell remainder has
critical square budget O(N), uniformly over its bounded Borel values.
Its positive phase entropy, plus the velocity moment, pays
int rho log_+(rho/pi). The fact that dx pi(v)dv is infinite in x is
harmless for this positive-part truncation estimate.

Splitting rho/pi at L gives low weighted L2 norm O(sqrt(LT)) and
high L1 norm O((1+N)/log L). Integrating over the new annulus and
using compact-target Cauchy--Schwarz gives ELR3.2. For fixed old
heads, the probability reference zeta(x)pi(v) is finite and its
negative logarithm is paid by the initial/future moment. LAR's uniform
Borel approximation and old-law martingale passage therefore apply
on real phase space. Finite residual proposal uniqueness concerns
only that fixed old head.

The exact telescoping includes every changed OLD source. Its compact
response is paid by small-lag removal, source tail removal, bounded
continuous approximation of the fixed coefficient, and weak convergence
against positive-lag free kernels. The spatial target tails are then
paid by the two actual positive spatial laws, not by an unproved tail
estimate for a signed response.

The order of choices is correct: choose the target radius using the
uniform actual moment, then the new scale using both the old response
modulus and new-source estimate, before selecting the new bounded block.
This proves summable real L1 changes for the designated adaptive schedule.
It says nothing automatic about a merely fixed geometric ratio.

## 3. The phase-tag construction and overlap can be chosen together

The free real spatial density from either anchor is strictly positive
at positive ages, so the free overlap c_J is positive. Both old-head
moduli and source estimates can be paid at each stage before the new
focal clock is assigned. Choosing each total L1 error below c_J/8
preserves overlap at least 3c_J/4.

FGC/PTD's full-kernel smooth-test estimates need a minimum scale ratio,
not equality of successive ratios. Their digit subsequences and sign
arguments remain legal for the adaptively separated odd frequencies.
The raw laws are identified by CFU; phase-carrier gluing subsequently
changes no law or occupation. The corrected initial-law statement is
P(I=i)=1/2 and Law((X0,V0)|I=i)=delta_(x_i) tensor nu0, so the
velocity factor, not the anchor x_I, is independent of I.

## 4. One original finite channel forces the energy floor

Uniform velocity moments permit restricting departures to |v|<=R/4
while retaining overlap m_R>=m/2. The symmetric probability
r_R=(4R)^-1 on [-3R,-R] union [R,3R] is minorized by the original
kernel at rate

    gamma_R=4 lambda 3^(-1-sigma) R^-sigma.

For u in the two receiving intervals H_R, of total length 3R,
and any admitted departure v, r_R(u-v)=1/(4R). Disintegrating the
possibly singular conditional velocity law and convolving it with
this probability therefore gives tagged receiver density at least
rho_i^R/(8R), with the factor 1/2 for the fair tag included.

Thus receiver overlap is at least 3m_R/8. Its squared Bayes error
is at least half that overlap, because ab/(a+b)>=min(a,b)/2.
The elementary inequality

    |f_post-I|^2 <=2|f_post-f_pre|^2+2|f_pre-I|^2

and the original channel lower bound give exactly

    E_jump(f)>=gamma_R[3m_R/32-E_pre(f)].

The constants are fixed before any sharpness parameter. No product
formula for the actual density, coefficient replacement, receiver
trace limit, or independence of the prior velocity and tag is used.
The same calculation covers all finite heads with their respective
actual coefficients, since their overlap and moment bounds are uniform.

## 5. Scope

This excludes an O(alpha) jump-energy family of accurate common
decoders for these actual two-anchor laws, including arbitrary
correlated decoders. It improves the earlier regular Riesz-envelope
test by using actual spatial overlap.

The imported entropy theorem and adaptive old-head/source payments
remain explicit. A general full-amplitude hierarchy, or fixed gaps
without a separate argument, is not covered by ELR/ACE alone.
The target remains unresolved.
