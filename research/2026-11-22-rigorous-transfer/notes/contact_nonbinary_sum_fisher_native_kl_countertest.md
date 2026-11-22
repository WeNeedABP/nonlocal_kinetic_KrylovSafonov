# Nonbinary power fields need a gray term in a sum-Fisher/native-KL bound

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **NFK35**. Status: exact Gaussian two-atom diagnostic.
It is not a native kinetic counterexample and does not exclude a bound
which retains the actual gray height, its level derivative, or history.

## 1. The candidate distinction

For one PNS term let P=K_Gamma mu, a=K_Gamma(w mu), r=a/P,
R=P r^p and 0<p<1/2. Its copy Fisher and favorable variable-power
posterior KL are, respectively,

    V=p(1-p)int R |grad log r|^2,
    J=int R KL(Q_w(y,.)||Q_*(y,.))dy,                         (N1)

where Q_*=K_Gamma(y-z)mu(dz)/P and
Q_w=K_Gamma(y-z)w(z)mu(dz)/a. For a literal indicator weight,
the conditional KL equals -log r. For a positive nonconstant
weight it is instead

             KL(Q_w||Q_*)=E_(Q_w)log w-log r.                  (N2)

The negative first term in N2 cannot be discarded in a proposed
upper bound for V by the favorable native posterior KL. This
diagnostic proves that no finite constant C_p can satisfy

                            Gamma V<=C_p J                   (N3)

for all same-prior Gaussian observations and all 0<w<=1. Thus the
native gray/level correction in the proposed PNS route is a real
obligation, even though the analogous indicator-weight comparison
passes the elementary far-atom calibration.

## 2. Exact two-atom formulas

It suffices to take dimension one and Gamma=1. Let phi be the
standard Gaussian density, choose fixed 0<A<B<=1, and set

    mu_D=(delta_(-D/2)+delta_(D/2))/2,
    w(-D/2)=A,  w(D/2)=B,                 D>0.

Put t=Dy, theta(t)=1/(1+exp(-t)), and r(t)=A+(B-A)theta(t).
Direct Gaussian algebra gives

    P_D(y)=phi(D/2) exp(-y^2/2) cosh(Dy/2),
    grad_y log r= D(B-A)theta(1-theta)/r.                    (N4)

Under the weighted source posterior, the right atom has probability
eta(t)=B theta(t)/r(t). Hence its conditional KL is exactly

    j(t)=[A(1-theta)log A+B theta log B]/r-log r.               (N5)

It is strictly positive at every finite t because A!=B, and
vanishes exponentially as t tends to either infinity. More precisely,
j(t)=O(exp(-|t|)); this follows either by a Taylor expansion of the
two Bernoulli probabilities or by differentiating the displayed
smooth expression at theta=0 and theta=1.

Changing variable y=t/D in N1 gives

    V_D=p(1-p) D phi(D/2) int exp[-t^2/(2D^2)]
              cosh(t/2) r(t)^(p-2)(B-A)^2
                                    theta(t)^2(1-theta(t))^2 dt,

    J_D=phi(D/2)/D int exp[-t^2/(2D^2)]
                                      cosh(t/2) r(t)^p j(t)dt. (N6)

All constants A,B,p are fixed. The first integrand without the
Gaussian cutoff is positive, finite, and decays as O(exp(-3|t|/2)).
The second is positive, finite, and decays as O(exp(-|t|/2)).
Because A<=r<=B, there are no singular powers at either endpoint.
Dominated convergence therefore proves

    V_D/[D phi(D/2)] -> v_(A,B,p)>0,
    D J_D/phi(D/2) -> j_(A,B,p)>0,
    V_D/J_D ~ [v_(A,B,p)/j_(A,B,p)]D^2 ->infinity.             (N7)

This is an exact countertest to N3 for every fixed p in (0,1/2).
The two positive weights are essential: if the wrong atom has zero
weight, the native KL is -log r and its large rare-output saddle
is different from N6.

## 3. Fixed-box form and literal power weights

Equivalently keep the source atoms at -1/2 and 1/2, and let the
Gaussian variance be Gamma=D^(-2). Scaling y by D transforms this
experiment into N4--7. The scale-invariant ratio Gamma V/J still
diverges as D^2. Thus the failure is not an artifact of sending
positions to spatial infinity.

For any fixed k>=4 choose u(-1/2)=A^(1/k), u(1/2)=B^(1/k).
Then w=u^k is a literal power field on the source prior. Smooth
extensions with values in (0,1] and the prescribed atom values
exist. No derivative of that extension enters the observation
calculation. Taking B=1 permits one exactly saturated source.

The true height derivative of the positive PNS term, at a level H,
contains the source weight k(1/u-1). In this example its limiting
bulk contribution as Gamma tends to zero is

    (p/2)[ A^p k(A^(-1/k)-1)
                         +B^p k(B^(-1/k)-1)]>0.               (N8)

Thus N7 does not contradict a bound that also retains this genuine
gray/height resource. Even if A is chosen as close to one as desired,
its nonzero bulk term can dominate the exponentially small mixing
interface. Sending A to one without tracking that resource would
erase precisely the missing term.

One may add a third, oppositely colored atom far from these two to
make a disjoint two-color observation, but no such extension is
needed to refute the proposed single-term estimate. No native
source PDE, zero-birth history, common kinetic law, or target
counterexample is asserted.
