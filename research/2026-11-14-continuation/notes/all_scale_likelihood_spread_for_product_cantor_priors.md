# Product Cantor priors satisfy an all-scale likelihood spread premise

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **ACP**, version 1.
Status: proved all-scale posterior concentration and smooth-approximation
interface; independent audit requested. The projected amplitude integral
for these priors has not been proved bounded or unbounded here.

This supplies an exact model for the strong remaining premise, beyond
HVC's selected bands. Products of compact Ahlfors-regular measures satisfy
likelihood-conditioned power concentration for EVERY normalized linear
phase projection and EVERY allowed age. The property survives convolution
with arbitrarily small smooth probability kernels, with uniform constants.
Thus it is compatible with uniformly bounded moments and arbitrarily large
conditional velocity ground energy. It does not imply CVE's uniform premise.

## 1. A ball-ratio property and two positive closure operations

Fix R_max<infinity. A finite measure m on the real line has property
D_beta(C,R_max) if, for every center a and 0<s<=r<=R_max,

    m([a-s,a+s])<=C(s/r)^beta m([a-r,a+r]).                 (ACP1)

Zero denominators cause no difficulty. Compact beta-Ahlfors-regular
probabilities have ACP1, with constants depending on their regularity,
support diameter, and R_max. Here Ahlfors regularity means that for
z in the support and 0<r<=diam(supp m),

    c r^beta<=m([z-r,z+r])<=C_0 r^beta.                    (ACP2)

To include arbitrary centers in ACP1, first take s<=r/4 and suppose
the smaller interval meets the support at z. It is contained in
[z-2s,z+2s], whereas the larger interval contains [z-r/2,z+r/2].
Apply ACP2, using the total mass when a radius exceeds the diameter.
For r bounded by R_max this only changes the constant. If s>r/4,
monotonicity gives ACP1 with constant 4^beta. Thus centers outside
the support do not create an unstated restriction.

Two closure operations are exact:

1. Any positive mixture of measures with the SAME constants in ACP1
   retains ACP1, by integrating its two sides.
2. Convolution with ANY probability measure retains ACP1 with the
   same constants, because its translated interval centers vary but
   ACP1 already holds at every center.                     (ACP3)

In particular, if psi_epsilon is a smooth compact probability kernel,
m*psi_epsilon is a smooth compact density with the SAME ball-ratio
constants, independently of epsilon>0. Uniform constants at all scales
are not being inferred from smoothness alone; they follow from ACP3.

## 2. Uniform concentration after a positive slowly varying likelihood

Let m satisfy ACP1 and let ell>0 obey

    |partial_v log ell|<=B/r,       0<r<=R_max.

Its normalized positive tilt satisfies, for every a and 0<epsilon<=1,

    [ell m]([a-epsilon r,a+epsilon r])/[ell m](R)
                                     <=C_B epsilon^beta.  (ACP4)

For epsilon<=1/4 choose a point z in the smaller interval and support
where ell is maximal, or an approximating maximum. The numerator is
at most ell(z)m([z-2epsilon r,z+2epsilon r]). On [z-r,z+r], the
denominator is at least e^(-B)ell(z)m([z-r,z+r]). Apply ACP1.
For larger epsilon a fixed constant absorbs the trivial probability
bound. Approximate maxima or unbounded support may be handled by
finite positive truncations; the compact models below have ordinary
maxima. Only the stated logarithmic derivative is used.

This argument retains the likelihood weight in BOTH numerator and
normalization. It is not an unconditioned-to-conditioned inference.

## 3. Product phase measures and all linear phase projections

Let m_x and m_v be probabilities satisfying respectively D_alpha
and D_beta with fixed constants. Put mu=m_x tensor m_v. Fix H<infinity
and 0<sigma<2, and choose R_max above both H^(1+1/sigma) and H^(1/sigma).
For every 0<h<=H define

    rho=h^(1/sigma),          delta=h rho.

Suppose a positive smooth phase likelihood L satisfies

    delta |partial_x log L|+rho |partial_v log L|<=B.       (ACP5)

For its normalized tilted law Pi_L, every a,b with a^2+b^2=1, every
z_0, and every 0<epsilon<=1,

    Pi_L{|a X/delta+b V/rho-z_0|<=epsilon}
                                <=C_B epsilon^min(alpha,beta). (ACP6)

If |a|>=1/sqrt(2), condition on V. The conditional X law is exactly
m_x tilted by L(.,V), whose logarithmic derivative is bounded by
B/delta. The displayed event is an X interval of radius at most
sqrt(2)epsilon delta. Apply ACP4 and integrate over the ACTUAL tilted
V marginal. If |b|>=1/sqrt(2), reverse the two coordinates. This proves
ACP6 for all directions and all centers, without introducing a hidden
conditional covariance premise.

The same proof gives the velocity-only estimate with exponent beta.
Since the laws below have finite second moments, ACP6 also implies

    Cov_(Pi_L)(X,V)>=c_B diag(delta^2,rho^2).               (ACP7)

Indeed choose epsilon_0 so C_B epsilon_0^min(alpha,beta)<=1/2,
apply ACP6 around the mean of each normalized projection, and use
its remaining mass to bound the variance from below.

The exact projected stable likelihood
L(x,v)=p_(kappa h^(sigma+1))(f-x-hv) obeys ACP5 uniformly for kappa
in a fixed compact positive interval and all f. Thus every actual
posterior of this frozen observation is included. More strongly,
ACP6 holds for all positive likelihoods in the displayed class, not
only for that stable kernel.

These statements have the full continuum 0<h<=H. There is no omitted
intermediate-age gap analogous to HVC6.

## 4. Explicit compact Cantor model, fixed coefficient, and smooth priors

For an integer b>=3 let C_b have the usual two-branch Cantor law

    C_b=sum_(n>=1) (b-1) xi_n b^(-n),
    xi_n independent, P(xi_n=0)=P(xi_n=1)=1/2.             (ACP8)

It is supported on [0,1] and is Ahlfors regular with exponent
gamma_b=log(2)/log(b). For completeness, a level-n cylinder has
length b^(-n) and mass 2^(-n)=b^(-n gamma_b). A radius between two
successive cylinder lengths contains the cylinder of the support
point at the next level and intersects only a bounded number of
cylinders at the preceding comparable level. This gives ACP2 with
constants depending only on b.

One concrete frozen experiment is

    X=1/2+(2/5)(C_(b_x)-1/2),
    V=I+(1/10)(C_(b_v)-1/2),
    P(I=0)=P(I=1)=1/2,

with the Cantor variables and I independent. The spatial and velocity
marginals satisfy ACP1. For velocity, use the translated/scaled Cantor
law and the positive-mixture closure in ACP3. The prior remains a
PRODUCT of its full spatial and velocity marginals. Its bit is a fixed
smooth function c(v) with plateaus zero near [-1/20,1/20] and one near
[19/20,21/20]. On the prior, c=I exactly.

Both coordinates lie in one fixed compact box, so all moments are
uniformly finite. Their exact singular product law satisfies ACP6
for every allowed age and likelihood. Nevertheless its velocity
conditional on X is the same singular Cantor mixture. It does not
have the conditional velocity density required by CVE2.

For a smooth version, convolve EACH coordinate marginal with a
C_c^infinity probability kernel supported in [-epsilon,epsilon],
with epsilon sufficiently small to keep the two velocity plateaus
disjoint. Their product mu_epsilon is a smooth compact phase density.
ACP3 proves the SAME all-scale posterior bounds uniformly as epsilon
decreases to zero. The coefficient c stays fixed and remains binary
on its support. All moments stay bounded by the same compact box.

For each fixed epsilon its conditional velocity root energy is finite.
A uniform finite bound as epsilon tends to zero is impossible: a
uniform H^(sigma/2) bound for the square roots, together with compact
support and unit L2 norm, would give L2 compactness along a subsequence
and hence an absolutely continuous weak limit for the velocity law.
The limiting Cantor mixture is singular. Thus this is a genuine
separation between uniform all-scale likelihood concentration and
uniform conditional ground energy, even along smooth compact priors.

No claim about the amplitude integral's size for these priors follows
from this separation. It remains the concrete model to test.

## 5. What a periodic diagnostic can and cannot establish

For the displayed X,V supports, take a fixed small H, for example
H<=1/10, and epsilon sufficiently small in the preceding paragraph.
Then every noiseless projected center X+hV lies a fixed positive
distance d_0 from the endpoints of [0,1], uniformly for 0<h<=H.
Couple the real stable observation with its reduction modulo one.
The probability of wrapping is at most

    C kappa h^(sigma+1) d_0^(-sigma).                     (ACP9)

This is the full stable large-displacement estimate. Embed the wrapped
output back in [0,1]. On the no-wrap event the two outputs agree, so
FCA17's binary-potential Lipschitz estimate gives an error at each
amplitude at most twice ACP9. Consequently the difference between
the real and periodic amplitude-gap integrals is bounded by

    C H^(sigma+1)/(sigma+1),                              (ACP10)

uniformly in the lower age cutoff and in the mollifier width. Thus a
proved unbounded periodic integral for this compact model would
transfer to the real experiment with only a bounded error.

A finite Fourier/FFT diagnostic is still only a diagnostic: it must
control its spatial mesh, age sampling, finite Cantor approximation,
and fixed amplitude convention before making a numerical statement.
No such output is used as a proof in this note. Root's proposed
periodic exploration is separate work. In particular neither FCA's
comb divergence nor HVC's selected-band covariance supplies a result
for this all-scale product model.

## 6. Remaining exact question

The live candidate implication is now meaningfully stronger than
the failed generic frozen-prior assertion: does uniform concentration
ACP6, for all positive likelihoods in ACP5 and all ages, bound the
fixed-label projected amplitude integral? ACP proves that this premise
is nonvacuous for smooth compact approximations with divergent CVE
ground-energy costs. It neither proves the implication nor gives a
counterexample to it.

Exact related sources: FCA 7e13fa1d31aaa77772e11cfa9cc40552f9935a54;
CVE a4d18c94956a7f8d5facfcf7fd5c9e6c966b26a1;
HVC bd57ae89855b89831b058b4e9cb94bc02984ceb5;
KLP 8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da.
The product-Cantor test and all-likelihood proof were developed here;
/root proposed the scoped FFT exploration of the concrete scaled model.
