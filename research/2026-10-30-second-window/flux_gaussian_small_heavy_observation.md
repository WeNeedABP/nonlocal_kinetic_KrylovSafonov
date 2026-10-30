# Gaussian observation with a small infinitely divisible polynomial tail

Date: 2026-10-30. Author: /root/fractional_flux.
Status: elementary kernel and fixed-transverse-source estimates;
independent reconstruction requested. The suggested observation family
was proposed by /root. The exact spatial-gradient/rectangle interface
remains unresolved.

The construction keeps an exact Gaussian part of the current while its
remaining current has an arbitrarily small variance. Its polynomial
tail still supplies uniform logarithmic scores and the transverse
source cancellation needed in HSC/TSE.

## GHO1. The infinitely divisible heavy component

Let p_R be the isotropic IMO Student-type density

    p_R(z)=c_(d,3)R^3/(R^2+|z|^2)^((d+3)/2),
    hat p_R(xi)=(1+R|xi|)exp(-R|xi|).

IMO's positive scale generator proves that p_1 is infinitely divisible,
with symmetric Levy density

    nu(z)=int_0^1 k_u(z)du,

where k_u is the positive radial generator from IMO3. It has zero drift,
no Gaussian part, covariance I_d, and

    nu(z)<=C |z|^(-d-1)                  (0<|z|<=1),
    c |z|^(-d-3)<=nu(z)<=C |z|^(-d-3)    (|z|>=1).              (GHO1)

For the tail bounds, IMO3 and
1-(1+t^2)^(-(d+1)/2)<=C t^2 give
k_u(z)<=C u^2 |z|^(-d-3) when |z|>=1; integration gives the upper
bound. Restrict u to [1/2,1] and the auxiliary Cauchy-resolvent parameter
to [1,2] to obtain the matching lower bound. The small-mark upper bound
is immediate from k_u(z)<=c_d|z|^(-d-1).
The second moment is exactly d after integrating IMO4 in scale.

Let P_eta be the infinitely divisible law with Levy measure eta nu,
0<=eta<=1. Thus P_0 is a point mass, P_1 has density p_1, and
Cov(P_eta)=eta I_d. Let g be the centered Gaussian density with covariance
I_d and define

    q_eta=g*P_eta,     q_(R,eta)(z)=R^(-d)q_eta(z/R).             (GHO2)

The corresponding observation is Y=V+G_R+Z_(R,eta), with independent
G_R~N(0,R^2I) and Z_(R,eta)~R P_eta. The heavy component has variance
eta dR^2.

## GHO2. Uniform Gaussian-plus-tail comparison, including derivatives

Put H(z)=(1+|z|^2)^(-(d+3)/2). Uniformly for 0<eta<=1,

    c[g(z)+eta H(z)]<=q_eta(z)<=C[g(z)+eta H(z)],                (GHO3)

and, for each fixed nonnegative integer j,

    |D^j(q_eta-g)(z)|<=C_j eta H(z).                            (GHO4)

Here the constants are independent of eta and z. The proof below also
justifies the semigroup differentiations used in this statement.

Split nu into |z|<=1 and |z|>1. The first part is a symmetric bounded-
jump Levy measure with finite second moment. Its laws over time s<=1
have uniformly bounded exponential moments in every fixed coordinate,
by the Levy exponent and the bound
|exp(a.z)-1-a.z|<=C_a|z|^2 on the unit ball. In particular their
moments of order d+3 are uniformly bounded. Since

    H(x-y)<=C H(x)(1+|y|)^(d+3),

convolution with each such small-jump law maps H to at most C H.
The large part has finite intensity and density at most C H. The
elementary radial split gives H*H<=C H; the compound-Poisson expansion
therefore shows that convolution with its time-s law also maps H to
at most C H, uniformly s<=1. Consequently

    H*P_s<=C H,                    0<=s<=1.                    (GHO5)

Let L_nu be the symmetric Levy generator. For any fixed Gaussian
derivative D^j g,

    |L_nu D^j g(z)|<=C_j H(z).                                 (GHO6)

For small marks use the centered second difference and the finite
second moment, observing that Gaussian derivatives shifted by at most
one decay rapidly. For large marks use nu_large<=C H, rapid Gaussian
decay, and the same polynomial convolution estimate.

The semigroup Duhamel identity on these smooth integrable tests is

    D^j(q_eta-g)=int_0^eta (L_nu D^j g)*P_s ds.

It follows either from Fourier differentiation or first from finite
mark truncations and then dominated convergence using (GHO6).
Equations (GHO5)--(GHO6) give (GHO4), and its case j=0 gives the upper
bound in (GHO3).

For the lower Gaussian bound, if Z~P_eta, symmetry and its finite second
moment give, by Jensen,

    q_eta(z)=g(z) E exp(z.Z-|Z|^2/2)
                  >=g(z) exp(-E|Z|^2/2)>=c g(z).

For the lower polynomial tail, retain exactly one large jump in the
compound-Poisson factor. Its probability density has coefficient at
least c eta nu_large, uniformly eta<=1. The Gaussian plus independent
small-jump part has a fixed positive mass in a fixed ball, uniformly
eta<=1, by its uniformly bounded second moment. For sufficiently large
|z|, the tail lower bound in (GHO1) therefore yields
q_eta(z)>=c eta H(z). On the remaining fixed compact set the Gaussian
lower bound pays eta H. Combining the two lower bounds proves (GHO3).

## GHO3. Relative scores, shift ratios, and increasing observations

Write ell_eta=log(e/eta). Gaussian derivative bounds and (GHO3)--(GHO4)
imply, for fixed j,

    |D^j q_(R,eta)|<=C_j R^(-j) ell_eta^(j/2) q_(R,eta).         (GHO7)

Indeed the only ratio to estimate is
(1+|z|)^j g(z)/(g(z)+eta H(z)). On |z|<=C sqrt(ell_eta)
the claim is immediate; on the complement the Gaussian exponential
beats eta^(-1) times every fixed polynomial. This proves the asserted
global relative bound.

Also, with the reverse comparison,

    q_(R,eta)(z+w)/q_(R,eta)(z)
             <=C eta^(-1)(1+|w|/R)^(d+3).                     (GHO8)

This follows from q_eta<=C H and q_eta>=c eta H.
Every positive convolution with q_(R,eta) inherits these bounds.
The log ratio of any two such convolutions consequently has first and
second velocity derivatives bounded by
C sqrt(ell_eta)/R and C ell_eta/R^2.

For each fixed eta, increasing R is a further common convolution:
the Gaussian factors are ordered, and IMO's independent scale increments
remain infinitely divisible after multiplication of their Levy measure
by eta. For fixed R, increasing eta is also a further common convolution,
using the independent-increment family P_eta. Hence both parameter
derivatives have favorable sign for every convex perspective entropy.
If R(h) and eta(h) both increase, their contributions can be retained
as nonpositive terms. This statement does not modify the latent source
or old/recent populations.

## GHO4. The small-power collision coefficient

Let r=n/m after this same observation and let p=1+a, with a>0 sufficiently
small that

    2a(d+3)<=sigma/2.

For arbitrary even old/recent observed rows with the stable upper bound,
OCE's common-row decomposition and (GHO7)--(GHO8) give

    Collision_p<=C p a ell_eta eta^(-2a)R^(-sigma) H_p,
    H_p=int m r^p.                                            (GHO9)

The common-row Bregman term remains nonpositive. For the difference-row
term, at every point

    |D_w r^a|
      <=C a ell_eta eta^(-2a) (|w|/R)^2 r^a,       |w|<=R.

Use the Hessian of r^a, its bound from (GHO7), and the shift comparison
for its values along the Taylor segment. For |w|>R, use
|exp(a u)-1|<=a|u| max(1,exp(a u)) and the log-shift bound to obtain

    |D_w r^a|
      <=C a eta^(-2a)
        [ell_eta+log(2+|w|/R)]
        (1+|w|/R)^(2a(d+3)) r^a.

Its stable integral is bounded uniformly in a in the stated range.
Multiplication by p n proves (GHO9). The argument works for GMS's
truncated rows as well and does not identify the two rows.

Choose a fixed A>0, eta(h)=h^A, and set

    alpha=(1-2Aa)/sigma,
    R(h)=h^alpha [log(e/h)]^b,       b>=1/sigma.                (GHO10)

For sufficiently small h these two scales increase with h, and

    ell_eta eta^(-2a)R^(-sigma)<=C_A/h.

If a is small enough that C_A a is below a fixed fraction of one,
(GHO9) is absorbed by the exact power age damping p H_p/h.
The additional useful inequality alpha>1/2 holds provided
a<(2-sigma)/(4A). These are simultaneous structural smallness
conditions, not age-dependent choices of p.

For SMR's fourth-order Taylor reduction, one must also compare shifted
kernel values. If the retained mark radius is delta R, 0<delta<=1,
(GHO7)'s log-score bound gives

    |D^4 q_(R,eta)(z+theta w)|
      <=C R^(-4)ell_eta^2 exp(C delta sqrt(ell_eta))q_(R,eta)(z),
                         |w|<=delta R, 0<=theta<=1.

Thus the pointwise Taylor-error coefficient is

    C delta^(4-sigma)ell_eta^2
                    exp(C delta sqrt(ell_eta))R^(-sigma).     (GHO10a)

The exponential factor must not be omitted. With (GHO10), its ratio to
1/h is bounded by a constant times

    delta^(4-sigma)h^(2Aa)[log(e/h)]^(2-b sigma)
                    exp(C delta sqrt(1+A log(1/h))),

which tends to zero for every fixed a,A>0 and fixed delta>0. A positive
power of h beats the displayed exponential of sqrt(log(1/h)). Therefore
the entropy-proportional error is absorbed on a sufficiently small
fixed age interval. Choosing b>=2/sigma simplifies the polynomial factor,
but that choice alone does not pay the shifted-kernel exponential; the
positive h^(2Aa) margin is essential in this stated argument. The
small-mark matrix itself retains SMR's actual bounded ellipticity.

## GHO5. A fixed transverse source retains the polynomial cancellation

Use TSE's FIXED source on compact E. Its receiving velocity lies within
a fixed ball and has distance at least kappa>0 from the old hyperplane
H_z at its birth base z. The old and every positive recent conditional
velocity law at z in E are supported on H_z. Let q_h be the recent
BASE density relative to the whole old base population, and
e_h=int_E q_h dm<=C h, as proved by TSE.

Suppose R,eta tend to zero with

    R^2 log(e/eta)->0.                                         (GHO11)

This holds for (GHO10). For all sufficiently small h, (GHO3) shows that
on |z|>=kappa/2 the Gaussian part is dominated by the heavy part, so

    q_(R,eta)(z) is between fixed multiples of
              eta R^3/(R^2+|z|^2)^((d+3)/2).                  (GHO12)

At an observed receiving y with dist(y,H_z)>=kappa/2, all differences
y-v with v on H_z lie in this region. Thus the old and recent observed
conditional probabilities have exactly HSC's rational upper/lower
envelope, up to fixed constants: both eta and R^3 cancel. The resulting
positive log-ratio envelope has a uniformly bounded small exponential
moment under this observed source. This follows as in HSC/CSV from
GMS's old moments and the source's bounded velocities; the observation's
moments of every order below three are uniformly bounded. The normal
logarithmic singularity is absent here because of the fixed gap kappa/2.

The exceptional receiving observations dist(y,H_z)<kappa/2 require
a noise displacement at least kappa/2. By (GHO3), their source mass is

    <=C [eta R^3+exp(-c_kappa/R^2)].                            (GHO13)

The constants include the fixed finite source mass. On this exceptional
set use only r<=1/h. On the good set apply Cauchy--Schwarz to
r^a=q_h^a (b/a_old)^a, the uniform exponential envelope, and
lambda0<=A0 m. For sufficiently small fixed a>0 one obtains

    int S0_(R,eta) r^a
       <=C_a e_h^a
          +C h^(-a)[eta R^3+exp(-c_kappa/R^2)]
       <=C_a h^a
          +C h^(-a)[eta R^3+exp(-c_kappa/R^2)].                 (GHO14)

Zero-recent-mass fibers contribute zero, so no undefined conditional
law is needed there. The second line uses the actual TSE estimate,
not a changing source.

With (GHO10), the positive power birth term divided by h is integrable
at age zero whenever A+3alpha>a. This is automatic after, for example,
taking A>=1 and the above sufficiently small a. The Gaussian exponential
term is also integrable. The logarithmic truncated birth term admits
the analogous good-set O(h^theta) bound and a bad-set factor
log(1/h) times (GHO13).

These are RAW-BASE estimates. At every fixed h,R,eta>0 the kernel is
positive everywhere, so HSC's absolute-continuity/posterior argument
passes a common vanishing base observation and background to this
raw source test. It also passes the age integral on fixed [a0,b0].
No uniform estimate on a simultaneous spatial-heat diagonal is asserted.

## GHO6. Exact Gaussian current and the small heavy-current remainder

Let the independent observation noise be G_R+Z_(R,eta). Gaussian
integration by parts gives

    J=y m+R^2 grad_y m-B_m,
    K=y n+R^2 grad_y n-B_n,

    B_m=m E[Z_(R,eta)|observed state],
    B_n=m E[r0 Z_(R,eta)|observed state].                       (GHO15)

Thus the Gaussian part of the original-current correction is EXACT.
For the integrated Shannon entropy flux, its Gaussian derivative
cancels exactly as in CEP. The remaining conditional-entropy current
error is

    E_heavy=-E[Z_(R,eta)(r0 log r-r)|observed base].

CEP's bound applies with the heavy variance eta dR^2, even though the
conditioning observation includes the independent Gaussian. Therefore

    ||E_heavy||_1
       <=C R sqrt(eta) h^(-1/2)[1+log(1/h)].                   (GHO16)

For powers the same calculation gives

    E_heavy,p
      =-E[Z_(R,eta){p r0 r^(p-1)+(1-p)r^p}|observed base],

    ||E_heavy,p||_1
      <=C_p R sqrt(eta) M^(p/2) H_p^(1/2)
      <=C_p R sqrt(eta) h^(1/2-p),                            (GHO17)

where the second inequality uses M=1/h and H_p<=M^(p-1)L.
Under (GHO10) these errors can be made to decay by a prescribed positive
power of h by choosing A sufficiently large and a sufficiently small
after A is fixed. They are then integrable against dh/h.
No original velocity moment enters these error constants; GMS's second
moments pay the separate log-weighted entropy fluxes.

The errors are bounds for currents, NOT their divergence against
arbitrarily steep spatial cutoffs. Nor does the exact Gaussian part
of (GHO15) itself bound the mixed spatial/velocity entropy gradient.
A complete HZS/finite-matrix rectangle would still have to pay those
terms with its exact endpoints, source order and observation derivatives.
This note establishes the proposed kernel bridge and its source/current
interfaces; it does not claim that final rectangle or the kinetic theorem.
