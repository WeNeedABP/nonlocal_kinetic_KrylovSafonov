# A bounded-score center driven by the full kinetic jump equation

Version RKC1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete auxiliary calculation, author-checked; separate review needed.**
This replaces the second-moment pressure equation in a center-tracking test
by a bounded velocity score evaluated through the actual jump generator.
It does not prove that the required concentrated posterior cores occur at
enough compatible kinetic scales.

## RKC1 — Actual-law setting and a robust local center

Let mu_t be the laws of an actual kinetic process with dX=V dt and velocity
jump compensator k(t,X,V,w)|w|^(-d-sigma)dw dt, 0<sigma<2, with zero drift
under symmetric truncation and 0<=k<=Lambda, k(w)=k(-w). The lower bound
lambda is used by AEB emissions, not by the center calculation below.
Assume the weak kinetic equation is valid for bounded smooth tests compact
in velocity whose transport derivative is bounded. No finite velocity
moment is assumed. One may also use the subprobability law killed at a
bounded measurable hazard q(t,x,v)<=Q; this adds -q mu to the forward
weak equation. Other exit-source measures are not covered by this notation.

Let phi_delta be a positive smooth spatial probability kernel satisfying

    |grad phi_delta|<=C_phi delta^(-1)phi_delta,

with bounded smooth derivatives, and put

    m_delta(t,x)=integral phi_delta(x-y) mu_t(dy,dv).

On positive-mass regions this is strictly positive. At (t,x), write pi_delta
for the probability law on velocity obtained by weighting mu_t with
phi_delta(x-y)/m_delta(t,x).

Choose a fixed smooth radial cutoff zeta with 0<=zeta<=1, which is one
on B_1 and zero outside B_2, and define the vector score

    chi(z)=z zeta(z),       chi_r(z)=r chi(z/r).

It is the gradient of a smooth radial scalar potential, so D chi is
symmetric. It equals the identity matrix on B_1 and is bounded globally;
write C_chi for a bound on its norm and negative part.

Suppose that, at a given point, for some a in R^d,

    pi_delta(B_(gamma r)(a))>=1-epsilon_0,         (RKC1.1)

where gamma<=1/8 and epsilon_0 is smaller than a fixed constant depending
only on chi. Then the equation

    F(t,x,b):=integral chi_r(v-b)phi_delta(x-y)mu_t(dy,dv)=0
                                                        (RKC1.2)

has a unique root in B_(r/2)(a). At every b in this ball,

    D(t,x,b):=integral D chi_r(v-b)phi_delta(x-y)dmu_t
                                  >=(m_delta/2)I.       (RKC1.3)

Indeed core velocities satisfy |v-b|<r and contribute the identity;
the remaining fraction contributes at worst -C_chi I. On the boundary
|b-a|=r/2, (b-a) dot F(t,x,b)<0 when epsilon_0 is sufficiently small.
The strictly convex local potential with gradient -F therefore has a
unique interior minimizer. Strong monotonicity and
|F(t,x,a)|<=m_delta r(gamma+2epsilon_0) also give

    |b-a|<=2(gamma+2epsilon_0)r.                  (RKC1.4)

The numerical smallness of gamma and epsilon_0 can be decreased once so
all displayed root-ball margins hold simultaneously. These constants are
fixed and independent of r, delta, and the law.

## RKC2 — Full jump generator bound for the score

For every velocity base v, increment evenness gives

    L chi_r(v-b)=(1/2)integral
         delta_w^2 chi_r(v-b) k(t,x,v,w)|w|^(-d-sigma)dw.

Since ||chi_r||_infinity<=Cr and ||D^2 chi_r||_infinity<=C/r, splitting
at |w|=r gives the uniform vector bound

    |L chi_r(v-b)|<=C(d,sigma,chi)Lambda r^(1-sigma). (RKC2.1)

It holds at every base, including arbitrarily large velocities. The score
is bounded and velocity-compact; the collision estimate does not assume
any moment of mu_t or differentiate k.

There is also a useful tail refinement. If |v-b|>=4r, chi_r and its first
derivatives vanish at the base, and a receiving contribution is possible
only for v+w in B_(2r)(b). Direct integration gives

    |L chi_r(v-b)|
       <=C Lambda r^(d+1)|v-b|^(-d-sigma).        (RKC2.2)

Thus very distant velocity outliers contribute less than the global bound
RKC2.1. No cancellation based on radial smoothness of k is used in this
refinement.

## RKC3 — Exact center equations with no moment closure

On an open region where the root of RKC1 remains nondegenerate, implicit
differentiation gives

    D partial_(x_i)b=partial_(x_i)F,
    D[(partial_t+b dot grad_x)b]
                         =partial_t F+b dot grad_x F,    (RKC3.1)

where the derivatives on the right hold b fixed. Applying the actual weak
kinetic equation to the bounded score test yields

    partial_t F+b dot grad_xF
      =-integral chi_r(v-b)[(v-b) dot grad_x phi_delta(x-y)]dmu_t
       +integral L chi_r(v-b)phi_delta(x-y)dmu_t
       -integral q chi_r(v-b)phi_delta(x-y)dmu_t.         (RKC3.2)

The last term is omitted without killing. Every transport integrand is
bounded in velocity: chi_r is supported where |v-b|<=2r. This is the exact
reason that infinite first or second moments of a full stable law do not
invalidate RKC3.2.

Using the concentrated core and RKC1.4, one obtains

    integral |chi_r(v-b)|dpi_delta
                                      <=C(gamma+epsilon_0)r,
    integral |v-b||chi_r(v-b)|dpi_delta
                                      <=C(gamma^2+epsilon_0)r^2.

Together with RKC1.3 and RKC2.1 these prove

    |grad_x b|<=C(gamma+epsilon_0)r/delta,          (RKC3.3)

    |(partial_t+b dot grad_x)b|
       <=C[(gamma^2+epsilon_0)r^2/delta
                       +Lambda r^(1-sigma)
                       +Q(gamma+epsilon_0)r].    (RKC3.4)

Unlike the pressure identity for the conditional mean, the collision term
in this center equation does not vanish. It is retained explicitly and
has the exact stable kinetic size r^(1-sigma). Rare large velocity outliers
do not replace this term by an unbounded second moment.

### Regularity and path evaluation

In a classical-in-time setting the preceding derivatives are ordinary.
More generally they hold in a sufficient actual weak setting as follows.
On compact x,b regions, the weak equation for the score and its derivatives
has bounded transport and collision integrands. Spatial convolution and
smoothness of chi give local uniform bounds also for their x,b derivatives.
Thus F is absolutely continuous in time with values locally in C1(x,b),
after choosing its weak-equation version. At almost every time the right
side of RKC3.2 is continuous in x,b, with a common null set of times.
The uniformly invertible root matrix therefore gives the corresponding
Caratheodory regularity for b. The chain rule along an absolutely continuous
kinetic path is then valid. A mere Lebesgue-a.e. differentiability claim
for a generic Lipschitz center would not by itself justify evaluation on a
possibly singular path; the common-time, continuous-space version is what
is used here. These weak regularity assertions can alternatively be imposed
as hypotheses if the chosen actual construction has not been checked to
provide them.

## RKC4 — AEB tracking cannot occur while a coherent kinetic-scale core persists

Fix the AEB core threshold eta and an emission scale r. Suppose

    delta>=L r^(1+sigma),

and consider an actual post-jump good segment on which the same continuous
root b is defined and the concentrated-core condition RKC1.1 holds. The
anchor has |V_(s-)-b(s,X_s)|<=eta r and r<|Delta V_s|<2r. Until the first
center displacement eta r, the good velocity event gives

    |V_t-b(t,X_t)|<=(2+3eta)r.

Consequently RKC3.3–4 imply, up to that stopping time,

    |d b(t,X_t)/dt|
       <=C[Lambda+(gamma+epsilon_0)/L
                   +Q(gamma+epsilon_0)r^sigma]r^(1-sigma).
                                                        (RKC4.1)

For r<=r_0, choose the AEB window constant epsilon_time additionally so

    C epsilon_time[Lambda+(gamma+epsilon_0)/L
                     +Q(gamma+epsilon_0)r_0^sigma]<eta/2.

Then over a window h=epsilon_time r^sigma the root cannot move by eta r.
This follows by the first-tracking-time contradiction, not by replacing the
actual trajectory with free transport. Thus an AEB tracking defect can only
occur after leaving the region where the coherent concentrated posterior
core and nondegenerate root condition hold, or after the post-jump good
event fails. The latter failure is already counted in AEB's persistence
estimate.

The statement does not bound the time spent outside that core region. In
particular, a first exit from the core region is not charged by its mere
instantaneous occupation without a separate argument.

## RKC5 — The remaining nonlinear obstruction

This calculation is valid for bounded-score tests of the full jump equation
and avoids the finite-moment-only loophole. It also avoids giving a few
large velocity outliers the second-moment weight that appears in MCT1.

Nevertheless, spatial smoothing can mix many different conditional velocity
centers even if each unsmoothed fiber is nearly monokinetic. Small projected
receiving volume does not currently imply RKC1.1 at delta comparable to
r^(1+sigma), nor does it supply coherent roots across all scales. Adjacent
scale coherence and the actual two-copy interaction estimate in MSC remain
relevant additional inputs. No uniform tracking-defect bound, nonlinear
density gain, projected occupation estimate, or Holder estimate is asserted.
