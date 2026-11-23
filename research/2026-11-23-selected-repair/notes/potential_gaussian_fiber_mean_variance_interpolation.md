# Gaussian-fiber mean-variance interpolation at the fractional power scale

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GFI37**.
Status: proved finite-Gaussian and full-stable coercivity inequalities for
arbitrary test functions. Their nonlinear identification with the actual
power receiving/copy current remains open.

## 1. Why this lemma is separated from a current claim

PJB37,
`potential_power_joint_bregman_and_capped_copy_frequency_balance.md`, exact
`9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`, audited at
`8065e3180dd401802d07fc6f751b1baa73341a6e`, identifies two quadratic
resources in a joint power Bregman: a small fixed-power decision term
and a Gaussian conditional-variance term. Its Fourier calibration
balances them at normalized frequency squared of order p.

The inequality below proves the corresponding p^(sigma/2) coercivity
for every test function on a Gaussian fiber, with no Fourier or flat
prior assumption. It does not assert that the nonlinear power Bregman
dominates this quadratic energy with the required parameter-uniform
weights, or that the resulting variance equals the literal copy.
Those are distinct obligations.

## 2. A finite Gaussian increment

Let Y and W be independent centered Gaussian vectors in R^d with
covariances I and rI, where r>0. Let 0<delta<=1. For a real function
f square-integrable under both N(0,I) and N(0,(1+r)I), define

    Delta_W f(Y)=f(Y+W)-f(Y),   V=Var[f(Y)].

Then

    E_W{Var_Y[Delta_W f(Y)]
                    +delta(E_Y Delta_W f(Y))^2}
       >=[delta r/(1+delta r)] V.                       (G1)

All centering in G1 is under the original Gaussian Y. The function
need not be smooth, monotone, positive, or a conditional expectation.

Here is a self-contained proof. Set

    A=Var[f(Y+W)],
    B=Var_W[E_Y f(Y+W)],
    C=Cov[f(Y+W),f(Y)],
    m=E f(Y+W)-E f(Y).

Orthogonal Hermite expansion for a centered Gaussian gives the two
contractions

    B<=r A/(1+r),        C<=sqrt(A V/(1+r)).           (G2)

Explicitly, standardize X=(Y+W)/sqrt(1+r). The correlations of X with
W/sqrt(r) and with Y are respectively sqrt(r/(1+r)) and 1/sqrt(1+r).
For a degree-n Hermite component, conditional expectation multiplies
its coefficient by that correlation to the power n. The centered
components have n>=1. Summing their squared coefficients proves the
first bound in G2. Applying Cauchy to the two Hermite expansions proves
the second. This also proves G2 by L2 approximation for every function
in the stated class.

Expanding the left side of G1 gives exactly

    A-(1-delta)B+V-2C+delta m^2.

Because delta<=1, G2 bounds it below by

    [(1+delta r)/(1+r)] A+V-2sqrt(A V/(1+r))+delta m^2
      >=[delta r/(1+delta r)]V.                       (G3)

The last step completes the square in sqrt(A). In particular, no
independence between f(Y+W) and f(Y), and no approximate output
factorization, is used.

## 3. Full stable subordination

Let gamma be N(m_0,s_0^2 I), let kappa=1/s_0, and write
`Delta_w f(y)=f(y+w)-f(y)`. Let nu_sigma be the full isotropic stable
measure normalized by

    int(1-cos(xi.w))nu_sigma(dw)=|xi|^sigma,
    beta=sigma/2 in (0,1).

Then the exact lower bound is

    int nu_sigma(dw){Var_gamma(Delta_w f)
                           +delta(E_gamma Delta_w f)^2}
       >=2^beta Gamma(1+beta) delta^beta kappa^sigma
                                             Var_gamma(f).     (G4)

It is valid as a nonnegative extended-integral inequality, for example
for every bounded measurable f. No truncation of the physical tails is
made. Smoothness is needed only if a finite energy rather than an
extended one is desired.

To prove G4, use the actual Gaussian mixture of the stable measure:

    nu_sigma(dw)=int_0^infinity G_s(dw)nu_beta(ds),
    G_s=N(0,2sI),
    nu_beta(ds)=beta/Gamma(1-beta) s^(-1-beta)ds.

After translation and scaling, G1 applies with r=2s kappa^2.
Tonelli is legitimate because both terms of the integrand are
nonnegative. The remaining scalar integral is

    int_0^infinity [2delta s kappa^2/(1+2delta s kappa^2)]
                                                     nu_beta(ds)
      =Gamma(1+beta)(2delta kappa^2)^beta.             (G5)

Indeed substitute t=2delta s kappa^2 and use
`int_0^infinity t^(-beta)/(1+t)dt
   =Gamma(beta)Gamma(1-beta)`.
This proves the stated constant and the full stable power delta^beta.

## 4. Arbitrary receiving compensators do not remove the variance

For any real number a_w depending on the mark but not on the hidden
Gaussian y,

    E_gamma[(a_w-Delta_w f)^2]+delta E_gamma[(Delta_w f)^2]
      >=Var_gamma(Delta_w f)+delta(E_gamma Delta_w f)^2.   (G6)

This is the exact variance decomposition of the first square, followed
by dropping its nonnegative mean error and the extra delta variance.
Consequently G4 remains a lower bound for the integral of the left
side of G6, uniformly over every such collection of compensators.

This is relevant to a receiving height chosen at a physical source:
that height can change with the source and jump mark, but it cannot
change with a hidden Gaussian output. G6 alone is a quadratic
statement. It does not replace a power receiving cost by a square.

## 5. Literal kinetic Gaussian fibers and arbitrary source laws

For the RTO/CFC covariances in current physical coordinates the blocks
are scalar multiples of the identity:

    Gamma=[[A I,B I],[B I,C I]], A>0, AC-B^2>0,
    S=C-B^2/A, kappa^2=1/S,
    Lw=(0,w).                                          (G7)

At a fixed source z and fixed observed position y_x, the original
Gaussian output velocity has covariance S I and its usual conditional
mean. A physical velocity mark keeps y_x fixed. Apply G4 on this
EXACT conditional noise fiber to any output test f(y_x,y_v), then
integrate against the Gaussian position density and any nonnegative
source measure. No density, compactness, or independence assumption on
that source measure is required.

The resulting right side is the original-source average of

    2^beta Gamma(1+beta)delta^beta kappa^sigma
                 Var_(Gaussian velocity noise | z,y_x)(f).     (G8)

It is a variance of observation noise conditional on the physical
source and observed position. It is NOT a variance under a posterior
resampled physical law and is not an actual particle occupation.

The test and source weight may depend on the revealed covariance.
G4 is then applied separately for each realized covariance and averaged
by Tonelli, retaining the product in G8. There is no deterministic
normalized-cap assumption here, because G4 estimates a full physical
stable energy and has not yet compared a capped covariance copy.
There is also no factorization of kappa^sigma from a covariance-
dependent decision variance.

## 6. Scale sharpness and the exact remaining interface

The power delta^beta cannot generally be improved for this isolated
Gaussian-fiber inequality. In one dimension take gamma=N(0,1) and
`f_delta(y)=sin(sqrt(delta)y)`. Direct Gaussian trigonometric formulas
give `Var_gamma f_delta` of order delta. Its full stable mean and
variance energies in G4 are each at most a constant times
`delta^(1+beta)`. One verification uses

    Delta_w f_delta(y)
       =sin(sqrt(delta)y)[cos(sqrt(delta)w)-1]
          +cos(sqrt(delta)y)sin(sqrt(delta)w),

the independence of the odd and even centered Gaussian components,
`Var(sin(sqrt(delta)Y))=O(delta)` and
`Var(cos(sqrt(delta)Y))=O(delta^2)`, followed by the literal stable
integrals of the squared sine and cosine increments. The squared
mean term has its additional prefactor delta. Thus its quotient by
Var f_delta is O(delta^beta), matching G4.

For the power application the relevant local fraction is of order p,
so G4 supplies exactly p^(sigma/2) once a valid quadratic extraction
from the actual joint Bregman is proved. Such an extraction must keep
the actual source-dependent weights and every true receiver; a
Gaussian noise tilted by an Euler test cannot silently be replaced by
gamma in G4. A separate argument must then compare the resulting
resource with the literal changed-decision capped copy. Neither step
is asserted here. The lemma proves the interpolation mechanism itself
for arbitrary Gaussian-fiber tests and arbitrary physical source laws.
