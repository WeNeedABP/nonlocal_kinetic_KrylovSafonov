# Uniformly paid actual residuals can have singular physical-maximizer receiver laws

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: self-contained smooth-solution calibration, self-checked;
independent review requested. No counterexample to the Holder target.

For every fixed 0<sigma<2, this note constructs smooth bounded exact
velocity-only solutions with uniformly bounded source, a uniform
C^(1,alpha) velocity bound for some alpha>max(0,sigma-1), and a
uniformly paid FULL quadratic-envelope residual at every center.
Nevertheless, pushing a uniform center mark through the actual
physical maximizer maps converges to a singular probability measure.
Thus these premises do not supply even a uniform absolute-continuity
modulus for that one-step physical receiver law.

The averaged intermediate map in DEG/IMC still has its proved upper
density bound. The distinction between original maximizers and actual
intermediate envelope centers is therefore substantive.

## BMC1. A singular homeomorphism with two Holder bounds

Choose p in (0,1), p!=1/2, and set

    m=min(p,1-p), M=max(p,1-p),
    alpha_+=-log(M)/log(2),
    kappa=-log(m)/log(2), alpha_-=1/kappa.

Both alpha_+,alpha_- belong to (0,1) and tend to 1 as p tends to
1/2. Choose p sufficiently close to 1/2 that

    alpha:=min(alpha_+,alpha_-)>max(0,sigma-1).           (BMC1.1)

On binary sequences give digit 1 probability p and digit 0 probability
1-p, independently. Push this product probability to [0,1] by binary
expansion, and call it mu_p. Every dyadic interval of length 2^(-k)
has mass between m^k and M^k. The ambiguity at dyadic endpoints has
zero mass because the largest level-k cylinder mass tends to zero.

For an interval I in [0,1] of length ell<=1,

    (ell/4)^kappa<=mu_p(I)<=3 ell^(alpha_+).              (BMC1.2)

For the upper bound choose level-k intervals with
2^(-k)<=ell<2^(-k+1); I meets at most three such intervals. For the
lower bound I contains a dyadic interval of length at least ell/4.
The dyadic cylinder bounds then prove (BMC1.2).

Let beta(c)=mu_p([0,c]) on [0,1], and extend beta(c)=c outside
[0,1]. Its restriction to [0,1] is a continuous strictly increasing
homeomorphism: no atoms gives continuity and every open interval has
positive mass. The bounds above, and a split into the inside/outside
parts of an interval crossing 0 or 1, give global constants c_p,C_p
such that for 0<y-x<=1,

    c_p |y-x|^kappa <= beta(y)-beta(x)
                               <= C_p |y-x|^(alpha_+). (BMC1.3)

Inverting the first bound gives an alpha_--Holder bound for
Psi=beta^(-1). For increments larger than the fixed small threshold,
bounded displacement from the identity supplies the harmless enlarged
constant. Thus both beta and Psi are locally uniformly alpha-Holder,
and beta-id is supported in [0,1].

## BMC2. The singularity is explicit

Let E_p be the set of binary expansions whose limiting frequency of
digit 1 is p. Then mu_p(E_p)=1 and |E_p|=0. One can verify both
statements without a density theorem: for independent Bernoulli
digits of mean q, the fourth centered moment of their first k sum
is at most C k^2. Hence

    P(|k^(-1)sum_(j=1)^k X_j-q|>epsilon)
                                  <=C/(epsilon^4 k^2).

Borel--Cantelli for rational epsilon>0 gives limiting frequency q.
Apply this with q=p under mu_p and q=1/2 under Lebesgue measure.
Therefore mu_p and Lebesgue measure are mutually singular.

The probability-integral identity beta_#mu_p=1_[0,1]dc follows
directly from strict monotonicity and the defining distribution
function: the preimage of [0,t] is [0,Psi(t)], of mu_p mass t.
Consequently beta(E_p) has Lebesgue measure 1, whereas

    nu:=beta_#(1_[0,1] dc)
    satisfies nu(beta(E_p))=|E_p|=0.                   (BMC2.1)

Its complementary receiving set N=[0,1]\beta(E_p) is null and has
nu(N)=1. Thus nu is a SINGULAR probability measure, not merely an
absolutely continuous measure with holes. All sets used here are
Borel because E_p is Borel and beta is a homeomorphism.

## BMC3. Smooth maps retain both Holder estimates uniformly

Let eta_epsilon be a nonnegative even smooth mollifier, positive on
the interior of its support [-epsilon,epsilon], with epsilon<1/4.
Define

    beta_epsilon(c)=c+[(beta-id)*eta_epsilon](c)
                   =beta*eta_epsilon(c).                (BMC3.1)

The second equality uses the zero first moment of the mollifier.
The derivative beta_epsilon' is the convolution of the positive
distributional derivative of beta with eta_epsilon. That derivative
measure has positive mass on every open interval. Hence
beta_epsilon'>0 everywhere. Each beta_epsilon is a smooth increasing
global bijection, equal to the identity outside
[-epsilon,1+epsilon], with smooth inverse Psi_epsilon.

Convolving the two increment inequalities (BMC1.3) proves them for
beta_epsilon with the SAME constants c_p,C_p. In particular the
inverse maps Psi_epsilon have a uniform alpha_--Holder bound by the
same inversion argument. This step does not assume a uniform lower
bound on beta_epsilon'. No such derivative bound is available.

The maps beta_epsilon converge uniformly to beta, and their inverses
converge uniformly to Psi. Uniform inverse convergence follows, for
example, by applying the common inverse modulus to the uniform error
in beta_epsilon. Their displacements from the identity are all
bounded by 1 and have support in one fixed compact interval.

## BMC4. Reconstruct actual smooth potentials and their exact envelopes

Fix B>0 and first define

    F_epsilon^0(v)=2B integral_(-infinity)^v
                                  [r-Psi_epsilon(r)]dr.

Subtract its minimum and call the resulting function F_epsilon.
The derivative is supported in [-epsilon,1+epsilon], has absolute
value at most 2B, and is uniformly alpha_--Holder. Therefore

    0<=F_epsilon<=3B,
    ||F_epsilon'||_infinity<=2B,
    [F_epsilon']_alpha<=C(B,p).                         (BMC4.1)

All F_epsilon are smooth. Put H_epsilon(v)=Bv^2-F_epsilon(v).
Then H_epsilon'=2B Psi_epsilon is strictly increasing, so the unique
global maximizer of

    g_epsilon(c)=sup_v[F_epsilon(v)-B(v-c)^2]

is precisely v=beta_epsilon(c). The exact envelope derivative is

    g_epsilon'(c)=2B(beta_epsilon(c)-c).                 (BMC4.2)

It is uniformly alpha_+-Holder, and g_epsilon stays in [0,3B].
Both F_epsilon and g_epsilon consequently have uniform C^(1,alpha)
bounds. At every contact their first derivatives agree:
F_epsilon'(beta_epsilon(c))=g_epsilon'(c).

Notice that H_epsilon is convex, but its curvature has no structural
positive lower or finite upper bound. The original potential retains
F_epsilon''<=2B, while its lower second derivative may degenerate.

## BMC5. Full receiving energy and the original source stay bounded

At v=beta_epsilon(c) define

    R_epsilon(c,w)=exp(F_epsilon(v)-F_epsilon(v+w))
                         -exp(g_epsilon(c)-g_epsilon(c+w)).

The exact translated competitor gives R_epsilon>=0. The common first
derivative and the uniform C^(1,alpha) bounds imply, for |w|<=1,

    0<=[g_epsilon(c+w)-g_epsilon(c)]
                   -[F_epsilon(v+w)-F_epsilon(v)]
                               <=C(B,p)|w|^(1+alpha).

Therefore

    R_epsilon(c,w)<=exp(3B)C(B,p)|w|^(1+alpha)
                                                   for |w|<=1,
    R_epsilon(c,w)<=exp(3B)                         for |w|>1.

For any row bounded above by Lambda|w|^(-1-sigma), this gives

    E_epsilon(c):=integral R_epsilon(c,w)K_c(w)dw
      <=2 Lambda exp(3B)
                  [C(B,p)/(1+alpha-sigma)+1/sigma].       (BMC5.1)

The bound is uniform in epsilon and c, and the denominator is positive
by (BMC1.1). This is the FULL actual receiving residual. The test
phi=g_epsilon is smooth and globally valid at every center.

For a constant allowed row K(w)=kappa_0|w|^(-1-sigma), define

    f_epsilon(t,x,v)=exp(-F_epsilon(v)),
    h_epsilon(v)=-L_K f_epsilon(v).                      (BMC5.2)

These functions solve T f_epsilon=L_K f_epsilon+h_epsilon exactly.
They are smooth, bounded between exp(-3B) and 1, and have a uniform
C^(1,alpha) velocity bound. Even pairing and the first-order Taylor
remainder give

    ||L_K f_epsilon||_infinity
              <=C [1/(1+alpha-sigma)+1/sigma],           (BMC5.3)

with constants depending only on the fixed parameters and p. Thus
the original source norm is uniform as well. In particular the
original solutions are uniformly Lipschitz in velocity and constant
in physical time and position: they do not challenge the target.

## BMC6. No uniform absolute-continuity modulus for physical maximizers

Each smooth pushforward

    nu_epsilon=(beta_epsilon)_#(1_[0,1] dc)

has a density, by the ordinary smooth inverse formula. Uniform
convergence of beta_epsilon gives weak convergence nu_epsilon to
the singular probability nu in (BMC2.1).

Suppose these densities had a common absolute-continuity modulus.
Take the null receiving set N carrying all of nu, and an open set
O containing it with arbitrarily small Lebesgue measure. Portmanteau
gives liminf nu_epsilon(O)>=nu(O)=1, contradicting that modulus.
Hence no such uniform modulus exists. In particular there is no
uniform L^p receiving-density bound for any p>1, no uniform entropy
bound implying uniform integrability, and no uniform density ceiling
for this physical maximizer pushforward.

The RNC noncompression estimate is not contradicted: beta is a
continuous strictly increasing homeomorphism and no entire nontrivial
center interval collapses to one point. Concentration on a null
receiving set is a different measure-theoretic property.

By contrast, the intermediate map z=(c+beta(c))/2 always has a
2-Lipschitz inverse and sends a bounded-density center input to a
receiving density bounded by 2 in one dimension. This is the actual
DEG/IMC mechanism, which survives the present calibration.

## BMC7. Dimension and interior use

For d>1 let F_epsilon(v)=F_epsilon(v1); the other components of the
maximizer map are the identity. Polar integration of the uniform
|w|^(1+alpha) remainder proves the same source and energy bounds
with dimension-dependent constants. Pushing a uniform product box
gives a singular receiving law supported on a product null set.

The fixed rescaling F^rho(v)=rho^2 F(v/rho), together with
beta^rho(c)=rho beta(c/rho), places the active velocities and
centers inside any prescribed fixed interior velocity ball. The
equation is still solved by choosing its actual bounded source as
in (BMC5.2). No exterior-domain ambiguity is used.

The next constructive use is therefore the paid intermediate-center
law and residual telescope, with its actual physical-location and
source-history obligations. Replacing that law by the physical
maximizer law would lose a property genuinely absent in this class.
